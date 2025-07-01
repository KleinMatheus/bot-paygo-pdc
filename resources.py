import configparser

def get_ini(session, key):
    config= configparser.ConfigParser()
    config.read('cliente.ini')
    
    return config[session][key]
