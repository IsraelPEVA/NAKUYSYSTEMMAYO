use axum::{
    routing::post,
    Router, Json,
    extract::State,
};
use std::sync::Arc;
use serde::{Deserialize, Serialize};
use bcrypt::{hash, verify, DEFAULT_COST};
use crate::state::AppState;
use crate::utils::auth::generar_token;

pub fn routes() -> Router<Arc<AppState>> {
    Router::new()
        .route("/register", post(registrar_usuario))
        .route("/login",    post(login_usuario))
}

#[derive(Deserialize)]
pub struct AuthPayload {
    pub nombre: String,
    pub pass: String,
}

#[derive(Serialize)]
pub struct AuthResponse {
    pub status: String,
    pub usuario: Option<String>,
    pub token: Option<String>,
    pub mensaje: String,
}

pub async fn registrar_usuario(
    State(state): State<Arc<AppState>>,
    Json(payload): Json<AuthPayload>,
) -> Json<AuthResponse> {
    let hashed = match hash(&payload.pass, DEFAULT_COST) {
        Ok(h) => h,
        Err(_) => return Json(AuthResponse { 
            status: "error".into(), usuario: None, token: None, mensaje: "Error al cifrar contraseña".into() 
        }),
    };

    // Usamos el query! de sqlx que verificará contra la DB real
    let res = sqlx::query!(
        "INSERT INTO usuarios (nombre, password_hash, created_at) VALUES (?, ?, ?)",
        payload.nombre, hashed, chrono::Utc::now().to_rfc3339()
    )
    .execute(&state.db)
    .await;

    match res {
        Ok(_) => Json(AuthResponse {
            status: "ok".into(),
            usuario: Some(payload.nombre),
            token: None,
            mensaje: "Usuario registrado con éxito".into(),
        }),
        Err(e) => Json(AuthResponse {
            status: "error".into(),
            usuario: None,
            token: None,
            mensaje: format!("Error al registrar: {}", e),
        }),
    }
}

pub async fn login_usuario(
    State(state): State<Arc<AppState>>,
    Json(payload): Json<AuthPayload>,
) -> Json<AuthResponse> {
    let row = sqlx::query!(
        "SELECT nombre, password_hash FROM usuarios WHERE nombre = ? LIMIT 1",
        payload.nombre
    )
    .fetch_optional(&state.db)
    .await
    .unwrap_or(None);

    if let Some(u) = row {
        // En MySQL, password_hash puede venir como Option o String dependiendo del driver
        let pass_hash = u.password_hash.clone().unwrap_or_default();
        let ok = verify(&payload.pass, &pass_hash).unwrap_or(false);
        
        if ok {
            let token = generar_token(&u.nombre);
            return Json(AuthResponse {
                status: "ok".into(),
                usuario: Some(u.nombre),
                token: Some(token),
                mensaje: "Login exitoso".into(),
            });
        }
    }

    Json(AuthResponse {
        status: "error".into(),
        usuario: None,
        token: None,
        mensaje: "Credenciales inválidas".into(),
    })
}
