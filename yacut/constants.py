from string import ascii_letters, digits
COUNT_ELEMENTS_IN_SHORT = 6
ALF_FOR_SHORT_LINK = ascii_letters + digits
SHORT_LINK_PATTERN = r'^[a-zA-Z0-9]{1,16}$'
NOT_ALLOWED_SHORT_LINKS = ('files', )
MAX_LENGTH_SHORT_LINK = 16
LINK_REGEN_ATTEMPTS = 5