use dotenvy::dotenv;
use axum::{
    routing::{get, post},
    Router,
};
use sqlx::sqlite::SqlitePoolOptions;
use std::sync::Arc;
use tokio::net::TcpListener;
use tower_http::cors::{CorsLayer, Any};

mod config;
mod models;
mod routes;
mod services;
mod state;
mod utils;

use state::AppState;

#[tokio::main]
async fn main() {
    dotenv().ok();

    // ── Crear la base de datos si no existe ───────────────────────────────────
    // Esto resuelve "unable to open database file" en tiempo de compilación
    // porque sqlx::query! verifica las queries contra la DB real.
    let pool = SqlitePoolOptions::new()
        .max_connections(5)
        .connect("sqlite:nakuy.db?mode=rwc")  // rwc = read-write-create
        .await
        .expect("Error conectando a SQLite. Verifica permisos en la carpeta.");

    sqlx::migrate!("./migrations")
        .run(&pool)
        .await
        .expect("Error ejecutando migraciones");

    let state = Arc::new(AppState { db: pool });

    let cors = CorsLayer::new()
        .allow_origin(Any)
        .allow_methods(Any)
        .allow_headers(Any);

    let app = Router::new()
        // ── Rutas existentes ───────────────────────────────────────────────
        .nest("/api/mediciones", routes::mediciones::routes())
        .nest("/api/valvula",    routes::valvula::routes())
        .nest("/api/alertas",    routes::alertas::routes())
        .nest("/api/dispositivo", routes::dispositivo::routes())
        .nest("/api/auth",       routes::auth::routes())
        .nest("/api/acciones",   routes::acciones::routes())
        .route("/api/nivel",       get(routes::mediciones::nivel_actual))
        .route("/api/simular",     post(routes::mediciones::simular_dato))
        // ── Rutas IA ──────────────────────────────────────────────────────
        .nest("/api/prediccion", routes::prediccion::routes())
        .with_state(state)
        .layer(cors);

    println!("🚀 NakuySystem backend en http://0.0.0.0:8080");
    println!("🧠 IA: GET /api/prediccion");
    println!("📋 Endpoints: /api/nivel /api/simular /api/valvula /api/alertas");

    let listener = TcpListener::bind("0.0.0.0:8080")
        .await
        .unwrap();

    axum::serve(listener, app)
        .await
        .unwrap();
}
