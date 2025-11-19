# URLs
PARAM_BASE_URL = "https://sneakpeek.luranasoft.com/"

# Credenciales de prueba
TEST_USERS = {
    "admin": {
        "username": "admin_user",
        "password": "admin_pass123",
        "email": "admin@test.com"
    },
    "regular": {
        "username": "test_user",
        "password": "test_pass123", 
        "email": "user@test.com"
    }
}

# Selectores CSS
SELECTORS = {
    "login": {
        "username_input": '[name="username"]',
        "password_input": '[name="password"]',
        "submit_button": '[type="submit"]',
        "error_message": '.alert-error'
    },
    "dashboard": {
        "welcome_message": '.welcome-text',
        "logout_button": '#btn-logout'
    }
}

# Datos de prueba
TEST_DATA = {
    "valid_email": "test@example.com",
    "invalid_email": "invalid@email",
    "phone_number": "+1234567890",
    "address": "Calle Principal 123"
}

# Configuración de tiempo
TIMEOUTS = {
    "short": 1000,
    "medium": 5000,
    "long": 10000
}