// src/models/mod.rs
// Declara los submodelos del proyecto.
// Sin este archivo Rust no encuentra las carpetas models/ y services/
// y lanza el error E0583 "file not found for module".
pub mod alerta;
pub mod dispositivo;
pub mod medicion;
