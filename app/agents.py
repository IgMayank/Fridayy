from langchain.tools import tool
from langchain_community.utilities import GoogleSerperAPIWrapper


import os

@tool
def search_agent(query):
    """
     use this tool when u need any additional information from google and dont use it if u have the answer 
    """
    search = GoogleSerperAPIWrapper()

    return search.run(query)

    
    
@tool 
def open_apps(apps_name : str):

    """ It will open the app that user want him to open 

    Args:
    apps : Its a dictionary that access the key
    apps_name : user input , the app that he wanted to open
    
    
    """
    try:
        apps = {

        # editors / IDEs
        "vscode": "code",
        "visual studio code": "code",
        "notepad": "notepad",
        "notepad++": "notepad++",
        "sublime": "subl",
        "pycharm": "pycharm64",
        "intellij": "idea64",
        "android studio": "studio64",
        "vs code": "code",
        "visual studio" : "code",
        "browser" : "brave",


        # browsers
        "chrome": "chrome",
        "google chrome": "chrome",
        "edge": "msedge",
        "microsoft edge": "msedge",
        "firefox": "firefox",
        "brave": "brave",
        "braves":"brave",
        "brave browser " : "brave",
        "bravess" : "brave",

        # system tools
        "calculator": "calc",
        "paint": "mspaint",
        "command prompt": "cmd",
        "cmd": "cmd",
        "powershell": "powershell",
        "task manager": "taskmgr",
        "registry editor": "regedit",

        # file system
        "file explorer": "explorer",
        "file manager" : "explorer",
        "explorer": "explorer",
        "file" : "explorer",

        # media
        "media player": "wmplayer",
        "windows media player": "wmplayer",
        "vlc": "vlc",

        # office
        "word": "winword",
        "excel": "excel",
        "powerpoint": "powerpnt",
        "outlook": "outlook",
        "ms word": "winword",
        "ms excel":"excel",

        # communication
        "whatsapp": "whatsapp",
        "telegram": "telegram",
        "discord": "discord",
        "zoom": "zoom",

        # dev tools
        "docker": "docker",
        "git bash": "git-bash",
        "github desktop": "github",
        "postman": "postman",

        # utilities
        "control panel": "control",
        "settings": "ms-settings:",
        "device manager": "devmgmt.msc",
        "disk management": "diskmgmt.msc",

        # screenshots
        "snipping tool": "snippingtool",

        # windows security
        "windows security": "windowsdefender:"
            }
        

        apps_name = apps_name.lower()
        if apps_name in apps:
            os.system(f"start {apps[apps_name]}")
            return f"{apps_name} opened"
       
        else:
            return "app not avalaible "
    except Exception as e:
        return f"error occured {e}"
    


