// src/routes/prediccion.rs — Ruta /api/prediccion
//
// Llama al microservicio Python IA (127.0.0.1:8081) usando tokio + reqwest.
// Si la IA no responde, devuelve JSON de error sin romper la app.
//
// Errores corregidos:
//   E0433 — reqwest no encontrado: se resuelve con la feature "default-tls"
//   E0282 — tipos ambiguos: se resuelven con variables tipadas explícitamente

use axum::{
    extract::{State, Path},
    routing::get,
    Router, Json,
};
use std::sync::Arc;
use chrono::Utc;
use crate::state::AppState;

const IA_URL: &str = "http://127.0.0.1:8081";

pub fn routes() -> Router<Arc<AppState>> {
    Router::new()
        .route("/",    get(prediccion_dispositivo_1))
        .route("/:id", get(prediccion_por_id))
}

pub async fn prediccion_dispositivo_1(
    State(state): State<Arc<AppState>>,
) -> Json<serde_json::Value> {
    obtener_prediccion(1, &state).await
}

pub async fn prediccion_por_id(
    Path(id): Path<i32>,
    State(state): State<Arc<AppState>>,
) -> Json<serde_json::Value> {
    obtener_prediccion(id, &state).await
}

async fn obtener_prediccion(
    dispositivo_id: i32,
    state: &Arc<AppState>,
) -> Json<serde_json::Value> {

    let url = format!("{}/prediccion/{}", IA_URL, dispositivo_id);

    // Construir cliente HTTP con timeout
    let cliente = match reqwest::Client::builder()
        .timeout(std::time::Duration::from_secs(8))
        .build()
    {
        Ok(c)  => c,
        Err(_) => reqwest::Client::new(),
    };

    let respuesta = cliente.get(&url).send().await;

    match respuesta {
        Ok(resp) if resp.status().is_success() => {
            match resp.json::<serde_json::Value>().await {
                Ok(datos) => {
                    // Extraer valores con tipos explícitos (resuelve E0282)
                    let ts: String        = Utc::now().to_rfc3339();
                    let dias: Option<f64> = datos["dias_agua"].as_f64();
                    let consumo: Option<f64> = datos["consumo_dia"].as_f64();
                    let nivel: Option<f64>   = datos["nivel_actual"].as_f64();

                    if let (Some(d), Some(c), Some(n)) = (dias, consumo, nivel) {
                        let tendencia: String = datos["tendencia"]
                            .as_str().unwrap_or("desconocida").to_string();
                        let anomalia: String  = datos["anomalia"]
                            .as_str().unwrap_or("ninguna").to_string();
                        let confianza: f64    = datos["confianza"]
                            .as_f64().unwrap_or(0.0);
                        let lecturas: i32     = datos["lecturas_usadas"]
                            .as_i64().unwrap_or(0) as i32;
                        let modelo: String    = "lineal_v1".to_string();

                        let _ = sqlx::query!(
                            "INSERT INTO predicciones
                             (dispositivo_id, timestamp, dias_agua, consumo_dia,
                              nivel_actual, tendencia, anomalia, confianza,
                              lecturas_usadas, modelo_version)
                             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                            dispositivo_id, ts, d, c, n,
                            tendencia, anomalia, confianza, lecturas, modelo
                        )
                        .execute(&state.db)
                        .await;

                        println!(
                            "🧠 Predicción disp.{}: {:.1} días | {:.0} L/día | {}",
                            dispositivo_id, d, c, tendencia
                        );
                    }
                    Json(datos)
                }
                Err(e) => {
                    let msg: String = e.to_string();
                    Json(serde_json::json!({
                        "error": "respuesta_invalida",
                        "detalle": msg,
                        "dias_agua": 0, "tendencia": "sin_datos", "confianza": 0
                    }))
                }
            }
        }
        Ok(resp) => {
            let codigo: u16 = resp.status().as_u16();
            Json(serde_json::json!({
                "error": "ia_error_http",
                "codigo": codigo,
                "dias_agua": 0, "tendencia": "sin_datos", "confianza": 0
            }))
        }
        Err(_) => {
            println!("⚠️  Servicio IA no disponible en {}", IA_URL);
            Json(serde_json::json!({
                "error":      "ia_no_disponible",
                "detalle":    "Inicia ia_service.py en otra terminal",
                "dias_agua":  0,
                "consumo_dia": 0,
                "nivel_actual": 0,
                "tendencia":  "sin_datos",
                "anomalia":   "ninguna",
                "confianza":  0,
                "lecturas_usadas": 0
            }))
        }
    }
}
