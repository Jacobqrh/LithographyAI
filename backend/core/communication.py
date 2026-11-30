
try:
    import curio_engine
    RUST_AVAILABLE = True
except ImportError:
    curio_engine = None
    RUST_AVAILABLE = False


class CurioCommunication:

    def process_message(self, message: str):
        if RUST_AVAILABLE:
            if not curio_engine.validate_message(message):
                raise ValueError("Invalid message")

            return curio_engine.normalize_message(message)

        # Temporary Python fallback
        if not message.strip():
            raise ValueError("Invalid message")

        return " ".join(message.split())

    def get_priority(self, message: str):
        if RUST_AVAILABLE:
            return curio_engine.request_priority(message)

        return 3

    def count_words(self, message: str):
        if RUST_AVAILABLE:
            return curio_engine.count_words(message)

        return len(message.split())

    def engine_status(self):
        return {
            "rust_engine": (
                "online" if RUST_AVAILABLE else "not_compiled"
            )
        }
