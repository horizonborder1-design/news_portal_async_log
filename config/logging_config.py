import logging
from django.utils.log import RequireDebugTrue, RequireDebugFalse

class ConditionalConsoleFormatter(logging.Formatter):
    def format(self, record):
        fmt = '%(asctime)s [%(levelname)s] %(message)s'
        
        if record.levelno >= logging.WARNING:
            fmt += ' | %(pathname)s'
            
        if record.levelno >= logging.ERROR and record.exc_info:
            fmt += '\n%(exc_info)s'
            
        old_fmt = self._style._fmt
        self._style._fmt = fmt
        try:
            return super().format(record)
        finally:
            self._style._fmt = old_fmt


LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    
    'formatters': {
        'console': {
            '()': 'config.logging_config.ConditionalConsoleFormatter',
            'datefmt': '%Y-%m-%d %H:%M:%S',
        },
        'general': {
            'format': '%(asctime)s [%(levelname)s] %(module)s: %(message)s',
            'datefmt': '%Y-%m-%d %H:%M:%S',
        },
        'errors': {
            'format': '%(asctime)s [%(levelname)s] %(message)s | %(pathname)s\n%(exc_info)s',
            'datefmt': '%Y-%m-%d %H:%M:%S',
        },
        'security': {
            'format': '%(asctime)s [%(levelname)s] %(module)s: %(message)s',
            'datefmt': '%Y-%m-%d %H:%M:%S',
        },
        'email': {
            'format': '%(asctime)s [%(levelname)s] %(message)s | %(pathname)s',
            'datefmt': '%Y-%m-%d %H:%M:%S',
        }
    },
    
    'filters': {
        'require_debug_true': {
            '()': 'django.utils.log.RequireDebugTrue',
        },
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
    },
    
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'DEBUG',
            'formatter': 'console',
            'filters': ['require_debug_true'],
        },
        'general_file': {
            'class': 'logging.FileHandler',
            'filename': 'general.log',
            'level': 'INFO',
            'formatter': 'general',
            'filters': ['require_debug_false'],
            'encoding': 'utf-8',
        },
        'errors_file': {
            'class': 'logging.FileHandler',
            'filename': 'errors.log',
            'level': 'ERROR',
            'formatter': 'errors',
            'encoding': 'utf-8',
        },
        'security_file': {
            'class': 'logging.FileHandler',
            'filename': 'security.log',
            'level': 'DEBUG',
            'formatter': 'security',
            'encoding': 'utf-8',
        },
        'email_admins': {
            'class': 'django.utils.log.AdminEmailHandler',
            'level': 'ERROR',
            'formatter': 'email',
            'filters': ['require_debug_false'],
            'include_html': False,
        }
    },
    
    'loggers': {
        'django': {
            'handlers': ['console', 'general_file'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'django.request': {
            'handlers': ['errors_file', 'email_admins'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.server': {
            'handlers': ['errors_file', 'email_admins'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.template': {
            'handlers': ['errors_file'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.db.backends': {
            'handlers': ['errors_file'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.security': {
            'handlers': ['security_file'],
            'level': 'DEBUG',
            'propagate': False,
        }
    }
}