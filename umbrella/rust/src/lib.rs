//! isidium: a library of interoperable parts with module-swappable seams.
//!
//! Early development. This release holds the crate name while isidium is built in the open at
//! <https://github.com/take-tempo-public/isidium>; the Rust core arrives here as its contracts freeze.

/// The crate version.
pub const VERSION: &str = env!("CARGO_PKG_VERSION");

/// Where isidium is developed.
pub const REPOSITORY: &str = "https://github.com/take-tempo-public/isidium";

/// A one-paragraph description of the project and its development status.
pub fn describe() -> String {
    format!(
        "isidium {VERSION}: a library of interoperable parts with module-swappable seams. \
         Early development, in the open at {REPOSITORY}."
    )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn describe_names_version_and_repository() {
        let text = describe();
        assert!(text.contains(VERSION));
        assert!(text.contains(REPOSITORY));
    }
}
