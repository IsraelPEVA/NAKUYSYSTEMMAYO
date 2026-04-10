use axum::{Json, extract::{State, Path}, Router, routing::post};
use serde::{Deserialize, Serialize};
use std::sync::Arc;
use chrono::Utc;

use crate::state::AppState;
use crate::services::deteccion_fugas::detectar_fuga;


#[derive(Deserialize)]
pub struct SensorData {
    pub nivel: f32,
    pub temperatura: f32,
    pub flujo: f32,
    pub dispositivo_id: Option<i32>,
}

#[derive(Serialize)]
pub struct ApiResponse {
    pub status: String,
    pub fuga_detectada: Option<bool>,
    pub mensaje: Option<String>,
}

#[derive(Deserialize)]
pub struct ConfigDevice {
    pub nombre: Option<String>,
    pub capacidad_litros: Option<f32>,
    pub prototipo: Option<String>,
}

pub fn routes() -> Router<Arc<AppState>> {
    Router::new()
        .route("/", post(recibir_datos))
        .route("/:id", axum::routing::patch(actualizar_config))
}

pub async fn recibir_datos(
    State(state): State<Arc<AppState>>,
    Json(data): Json<SensorData>,
) -> Json<ApiResponse> {

    let dispositivo_id = data.dispositivo_id.unwrap_or(1);
    let fuga = detectar_fuga(data.flujo, data.nivel);
    let ts = Utc::now().to_rfc3339();

    let _ = sqlx::query!(
        "INSERT INTO mediciones (dispositivo_id, nivel_litros, temperatura_c, flujo_lpm, timestamp)
         VALUES (?, ?, ?, ?, ?)",
        dispositivo_id,
        data.nivel,
        data.temperatura,
        data.flujo,
        ts
    )
    .execute(&state.db)
    .await;

    if fuga {
        let msg = format!("Fuga detectada — flujo: {} lpm, nivel: {} L", data.flujo, data.nivel);
        let _ = sqlx::query!(
            "INSERT INTO alertas (dispositivo_id, tipo, mensaje, timestamp) VALUES (?, 'fuga', ?, ?)",
            dispositivo_id,
            msg,
            ts
        )
        .execute(&state.db)
        .await;
    }

    println!("📡 Datos recibidos → nivel: {}L  flujo: {} lpm  fuga: {}", data.nivel, data.flujo, fuga);

    Json(ApiResponse {
        status: "ok".into(),
        fuga_detectada: Some(fuga),
        mensaje: None,
    })
}

pub async fn actualizar_config(
    Path(id): Path<i32>,
    State(state): State<Arc<AppState>>,
    Json(cfg): Json<ConfigDevice>,
) -> Json<ApiResponse> {
    
    let mut query = String::from("UPDATE dispositivos SET ");
    let mut paramsCount = 0;

    if let Some(n) = cfg.nombre {
         let _ = sqlx::query!("UPDATE dispositivos SET nombre = ? WHERE id = ?", n, id).execute(&state.db).await;
    }
    if let Some(c) = cfg.capacidad_litros {
         let _ = sqlx::query!("UPDATE dispositivos SET capacidad_litros = ? WHERE id = ?", c, id).execute(&state.db).await;
    }
    if let Some(p) = cfg.prototipo {
         let _ = sqlx::query!("UPDATE dispositivos SET prototipo = ? WHERE id = ?", p, id).execute(&state.db).await;
    }

    Json(ApiResponse {
        status: "ok".into(),
        fuga_detectada: None,
        mensaje: Some("Configuración actualizada".into()),
    })
}
