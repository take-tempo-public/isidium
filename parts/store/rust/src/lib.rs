//! isidium-store: the governed store of isidium.
//!
//! Early development. This release holds the crate name while isidium is built in the open at
//! <https://github.com/take-tempo-public/isidium>; the store is built in Python today at <https://github.com/take-tempo-public/isidium-factory>, and its Rust core arrives here piece by piece.

/// The crate version.
pub const VERSION: &str = env!("CARGO_PKG_VERSION");

/// Where isidium is developed.
pub const REPOSITORY: &str = "https://github.com/take-tempo-public/isidium";

/// A one-paragraph description of the project and its development status.
pub fn describe() -> String {
    format!(
        "isidium-store {VERSION}: the governed store of isidium, a library of interoperable parts. \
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
