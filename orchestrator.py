
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_ad02521692'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import torch

class OrchestratorNodeMuter:
    NAME = "OrchestratorNode Muter autoconfig"
    DISPLAY_NAME = "Orchestrator Muter (auto config)"
    FUNCTION = "do_nothing"
    CATEGORY = "Logic"
    
    @classmethod
    def INPUT_TYPES(cls):
        return { "required": {} }

    RETURN_TYPES = ()
    OUTPUT_NODE = True

    def do_nothing(self):
        return ()    

class OrchestratorNodeToogle:
    NAME = "OrchestratorNode Bypass autoconfig"
    DISPLAY_NAME = "Orchestrator Bypass (auto config)"
    FUNCTION = "do_nothing"
    CATEGORY = "Logic"
    
    @classmethod
    def INPUT_TYPES(cls):
        return { "required": {} }

    RETURN_TYPES = ()
    OUTPUT_NODE = True

    def do_nothing(self):
        return ()        

class OrchestratorNodeGroupBypasser:
    NAME = "OrchestratorNode Group Bypasser"
    DISPLAY_NAME = "Orchestrator Group Bypasser"
    FUNCTION = "do_nothing"
    CATEGORY = "Logic"
    
    @classmethod
    def INPUT_TYPES(cls):
        return { "required": {} }

    RETURN_TYPES = ()
    OUTPUT_NODE = True

    def do_nothing(self):
        return ()
        
class OrchestratorNodeGroupMuter:
    NAME = "OrchestratorNode Group Muter"
    DISPLAY_NAME = "Orchestrator Group Muter"
    FUNCTION = "do_nothing"
    CATEGORY = "Logic"
    
    @classmethod
    def INPUT_TYPES(cls):
        return { "required": {} }

    RETURN_TYPES = ()
    OUTPUT_NODE = True

    def do_nothing(self):
        return ()
        
class AutomaticImageSwitcher:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {},
            "optional": {
                "image_1": ("IMAGE",),
                "image_2": ("IMAGE",),
                "image_3": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "switch_image"
    CATEGORY = "Logic"

    def switch_image(self, image_1=None, image_2=None, image_3=None):

        if image_1 is not None:
            return (image_1,)
        
        elif image_2 is not None:
            return (image_2,)
            
        elif image_3 is not None:
            return (image_3,)
            
        blank_image = _om.guarded_zeros((1, 64, 64, 3), dtype=torch.float32)
        return (blank_image,)
        
NODE_CLASS_MAPPINGS = { 
    "OrchestratorNodeToogle": OrchestratorNodeToogle,
    "OrchestratorNodeMuter": OrchestratorNodeMuter,
    "OrchestratorNodeGroupBypasser": OrchestratorNodeGroupBypasser,
    "OrchestratorNodeGroupMuter": OrchestratorNodeGroupMuter,
    "AutomaticImageSwitcher": AutomaticImageSwitcher
    }
NODE_DISPLAY_NAME_MAPPINGS = { 
    "OrchestratorNodeToogle": "OrchestratorNode Bypass autoconfig",
    "OrchestratorNodeMuter": "OrchestratorNode Muter autoconfig",
    "OrchestratorNodeGroupBypasser": "Orchestrator Group Bypasser",
    "OrchestratorNodeGroupMuter": "Orchestrator Group Muter",
    "AutomaticImageSwitcher": "Automatic Image Switch (3 inputs)"
    }