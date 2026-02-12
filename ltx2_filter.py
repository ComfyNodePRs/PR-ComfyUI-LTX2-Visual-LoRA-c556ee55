import torch
import comfy.utils
import comfy.sd
import folder_paths

class LTX2VisualOnlyLoRA:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "model": ("MODEL",),
                "lora_name": (folder_paths.get_filename_list("loras"), ),
                "strength": ("FLOAT", {"default": 1.0, "min": -10.0, "max": 10.0, "step": 0.01}),
            }
        }
    
    RETURN_TYPES = ("MODEL",)
    FUNCTION = "load_visual_lora"
    CATEGORY = "LTX2/AudioFix"

    def load_visual_lora(self, model, lora_name, strength):
        if strength == 0:
            return (model,)

        lora_path = folder_paths.get_full_path("loras", lora_name)
        lora = comfy.utils.load_torch_file(lora_path, safe_load=True)
        
        # Filter keys to remove audio-specific weights
        filtered_lora = {}
        for key, value in lora.items():
            # Targets audio blocks and vocoder pathways in LTX-2
            if not any(x in key.lower() for x in ["audio", "vocoder", "speech", "conditioning.audio"]):
                filtered_lora[key] = value
            else:
                print(f"[LTX2 AudioFix] Stripping audio-related weight: {key}")

        model_lora, _ = comfy.sd.load_lora_for_models(model, None, filtered_lora, strength, 0)
        
        return (model_lora,)