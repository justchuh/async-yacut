from string import ascii_letters, digits

COUNT_ELEMENTS_IN_SHORT = 6
LINK_REGEN_ATTEMPTS = 5
ALF_FOR_SHORT_LINK = ascii_letters + digits
MAX_LENGTH_SHORT_LINK = 16
SHORT_LINK_PATTERN = rf'^[a-zA-Z0-9]{{1,{MAX_LENGTH_SHORT_LINK}}}$'
NOT_ALLOWED_SHORT_LINKS = ('files',)