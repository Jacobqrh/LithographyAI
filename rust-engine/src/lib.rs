
use pyo3::prelude::*;


#[pyfunction]
fn normalize_message(message: &str) -> String {
    message
        .split_whitespace()
        .collect::<Vec<&str>>()
        .join(" ")
}


#[pyfunction]
fn validate_message(message: &str) -> bool {
    !message.trim().is_empty()
        && message.len() <= 100_000
}


#[pyfunction]
fn count_words(message: &str) -> usize {
    message.split_whitespace().count()
}


#[pyfunction]
fn request_priority(message: &str) -> u8 {
    let text = message.to_lowercase();

    if text.contains("urgent") || text.contains("emergency") {
        1
    } else if text.contains("quickly") || text.contains("asap") {
        2
    } else {
        3
    }
}


#[pyfunction]
fn process_batch(messages: Vec<String>) -> Vec<String> {
    messages
        .iter()
        .map(|message| normalize_message(message))
        .collect()
}


#[pymodule]
fn curio_engine(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(normalize_message, m)?)?;
    m.add_function(wrap_pyfunction!(validate_message, m)?)?;
    m.add_function(wrap_pyfunction!(count_words, m)?)?;
    m.add_function(wrap_pyfunction!(request_priority, m)?)?;
    m.add_function(wrap_pyfunction!(process_batch, m)?)?;

    Ok(())
}
