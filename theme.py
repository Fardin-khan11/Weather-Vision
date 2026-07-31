from database import get_setting, set_setting
from config import logger

def apply_theme(app, theme_name):
    try:
        app.style.theme_use(theme_name)
        set_setting("theme", theme_name)
        logger.info(f"Theme switched to {theme_name}")
    except Exception as e:
        logger.error(f"Error applying theme {theme_name}: {e}")
        
def get_current_theme():
    return get_setting("theme", "darkly")

def get_available_themes():
    return ["darkly", "superhero", "cyborg", "flatly", "litera", "cosmo", "solar", "pulse", "journal", "lumen", "sandstone", "united", "yeti", "morph", "simplex", "cerculean", "minty"]
