import string

def clean_text (message : str) :
    message = message.lower()
    message = message.translate(str.maketrans("", "", string.punctuation))
    message = message.split()
    return message