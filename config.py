class config:
    #configuration principale de l'appli

    APP_NAME = "Check Systeme"
    VERSION = "1.0.0"
    DEBUG = True

    # Server Flask
    HOST = "127.0.0.1"
    PORT = 5000

    #Monotoring
    STAT_REFRESH_INTERVAL = 3
    CPU_INTERVAL = 1
    MAX_HISTORY_SIZE = 50

    #Limites d'affichage
    MAX_PROCESS_DISPLAY = 10
    MAX_SERVICES_DISPLAY = 20
    MAX_LOGS_DISPLAY = 10


    #Seuil d'alert (en pourcentage)
    CPU_WARNING_THRESHOLD = 70
    CPU_CRITICAL_THRESHOLD = 90

    RAM_WARNING_THRESHOLD = 75
    RAM_CRITICAL_THRESHOLD = 85

    DISK_WARNING_THRESHOLD = 80
    DISK_CRITICAL_THRESHOLD = 90

    TEMP_WARNING_THRESHOLD = 75
    TEMP_CRITICAL_THRESHOLD = 85

    HEALTH_PENALTY_CPU_HIGH = 10
    HEALTH_PENALTY_CPU_CRITICAL = 20

    HEALTH_PENALTY_RAM_HIGH = 15
    HEALTH_PENALTY_RAM_CRITICAL = 25

    HEALTH_PENALTY_DISK_HIGH = 10
    HEALTH_PENALTY_DISK_CRITICAL = 20

    HEALTH_PENALTY_TEMP_HIGH = 15


    PING_COUNT = 2

    REQUIRE_AUTH = False

    SECRET_KEY = "changer-en-production"

    #export
    EXPORT_DIRECTORY = "exports"
    EXPORT_FORMAT = "txt"

    # interface
    COMMENDS_COLLAPSED_BY_DEFAULT= False
    SHOW_QUICK_STATS = True
    ENABLE_NOTIFICATIONS = True

    # developpement
    ENABLE_PROFILING = False
    LOG_COMMANDS = True

    COMMAND_CATEGORIES = {
        "monitoring": ["cpu", "ram", "espace", "dashboard", "health"],
        "network": ["ping", "network", "port"],
        "process": ["processus", "services", "kill"],
        "security": ["users", "security", "logs"],
        "diagnostics": ["sysinfo", "uptime", "temp", "battery"]
    }

    MESSAGES = {
        "welcome": "Bienvenue sur Check System",
        "error_permission" : "Permission refusée. Droits administrateur requis",
        "error_not_found": "Ressource non trouvée",
        "ereor_invalid_command": "Commande Invalide. Tapez 'help' pour l'aide",
        "success_kill": "Processus arrêté avec succès",
        "info_no_battery": "Pas de batterie détectée (PC de bureau)",
    }



