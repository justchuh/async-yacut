from string import ascii_letters, digits

COUNT_ELEMENTS_IN_SHORT = 6
ALF_FOR_SHORT_LINK = ascii_letters + digits
MAX_LENGTH_SHORT_LINK = 16
SHORT_LINK_PATTERN = '^[a-zA-Z0-9]{1,' + str(MAX_LENGTH_SHORT_LINK) + '}$'
NOT_ALLOWED_SHORT_LINKS = ('files', )
LINK_REGEN_ATTEMPTS = 5