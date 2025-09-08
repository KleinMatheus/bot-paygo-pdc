import configparser

def get_ini(session, key):
    config= configparser.ConfigParser()
    config.read('cliente.ini', encoding='utf-8')
    return config[session][key]
