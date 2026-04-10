use dotenvy::dotenv;
use axum::{
    routing::{get, post},
    Router,
    middleware::from_fn,
};
use sqlx::mysql::MySqlPoolOptions;
use std::sync::Arc;
use tokio::net::TcpListener;
use tower_http::cors::{CorsLayer, Any};

mod config;
mod models;
mod routes;
mod services;
mod state;
mod utils;
mod middleware;

use state::AppState;
use middleware::auth::auth_middleware;

#[tokio::main]
async fn main() {
    dotenv().ok();

    let database_url = std::env::var("DATABASE_URL")
        .expect("DATABASE_URL must be set in .env");

    let pool = MySqlPoolOptions::new()
        .max_connections(10)
        .connect(&database_url)
        .await
        .expect("Error conectando a MySQL. Verifica que el servicio esté corriendo.");

    let state = Arc::new(AppState { db: pool });

    // Configuración de CORS más segura (puedes restringir Any por dominios específicos)
    let cors = CorsLayer::new()
        .allow_origin(Any) // En producción, cambia esto a tu dominio real
        .allow_methods(Any)
        .allow_headers(Any);

    // Rutas protegidas que requieren JWT
    let api_protected = Router::new()
        .nest("/mediciones", routes::mediciones::routes())
        .nest("/valvula",    routes::valvula::routes())
        .nest("/alertas",    routes::alertas::routes())
        .nest("/dispositivo", routes::dispositivo::routes())
        .nest("/acciones",   routes::acciones::routes())
        .route("/nivel",       get(routes::mediciones::nivel_actual))
        .route("/simular",     post(routes::mediciones::simular_dato))
        .nest("/prediccion", routes::prediccion::routes())
        .layer(from_fn(auth_middleware));

    let app = Router::new()
        .nest("/api", api_protected)
        .nest("/api/auth", routes::auth::routes()) // Ruta pública para login/registro
        .with_state(state)
        .layer(cors);

    println!("🚀 NakuySystem backend (MySQL + JWT) en http://0.0.0.0:8080");
    println!("🧠 IA: GET /api/prediccion");
    println!("📋 Endpoints: /api/nivel /api/simular /api/valvula /api/alertas");

    let listener = TcpListener::bind("0.0.0.0:8080")
        .await
        .unwrap();

    axum::serve(listener, app)
        .await
        .unwrap();
}
