from .dynamic_combo import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

# Explicitly expose the JS folder mapping to the Web client engine
WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
