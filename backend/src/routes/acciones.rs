use axum::{
    routing::{get, post},
    Router, Json,
    extract::{State, Path},
};
use std::sync::Arc;
use serde::{Deserialize, Serialize};
use crate::state::AppState;

pub fn routes() -> Router<Arc<AppState>> {
    Router::new()
        .route("/:dispositivo_id", get(obtener_acciones))
        .route("/", post(registrar_accion))
}

#[derive(Serialize, Deserialize)]
pub struct Accion {
    pub id: String,
    pub dispositivo_id: i32,
    pub usuario: String,
    pub accion: String,
    pub icono: Option<String>,
    pub timestamp: String,
}

pub async fn obtener_acciones(
    Path(id): Path<i32>,
    State(state): State<Arc<AppState>>,
) -> Json<Vec<Accion>> {
    let rows = sqlx::query!(
        "SELECT id, dispositivo_id, usuario, accion, icono, timestamp 
         FROM historial_acciones WHERE dispositivo_id = ? ORDER BY timestamp DESC LIMIT 50",
        id
    )
    .fetch_all(&state.db)
    .await
    .unwrap_or_default();

    let result = rows.into_iter().map(|r| Accion {
        id: r.id,
        dispositivo_id: r.dispositivo_id as i32,
        usuario: r.usuario,
        accion: r.accion,
        icono: r.icono,
        timestamp: r.timestamp,
    }).collect();

    Json(result)
}

pub async fn registrar_accion(
    State(state): State<Arc<AppState>>,
    Json(data): Json<Accion>,
) -> Json<&'static str> {
    let _ = sqlx::query!(
        "INSERT INTO historial_acciones (id, dispositivo_id, usuario, accion, icono, timestamp)
         VALUES (?, ?, ?, ?, ?, ?)",
        data.id, data.dispositivo_id, data.usuario, data.accion, data.icono, data.timestamp
    )
    .execute(&state.db)
    .await;

    Json("ok")
}
