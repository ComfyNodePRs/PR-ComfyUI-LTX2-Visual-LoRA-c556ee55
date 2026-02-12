from .ltx2_filter import LTX2VisualOnlyLoRA

NODE_CLASS_MAPPINGS = {
    "LTX2VisualOnlyLoRA": LTX2VisualOnlyLoRA
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "LTX2VisualOnlyLoRA": "LTX-2 Visual-Only LoRA Loader"
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]