import os

class Config:
    SECRET_KEY = 'qqqqqq'
    DEBUG = True

class ConfigDevelopment(Config):
    pass

class ConfigProduction(Config):
    pass

class MailConfig(Config):
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_SSL = False
    MAIL_USERNAME = 'gogan.emi257@gmail.com'
    MAIL_PASSWORD = 'qenh wokn gyfj lpwq'
    MAIL_DEFAULT_SENDER = 'Pokémon Store <gogan.emi257@gmail.com>'
    MAIL_ASCII_ATTACHMENTS = True

config = {
    'development': ConfigDevelopment,
    'production': ConfigProduction,
    'mail': MailConfig   
}