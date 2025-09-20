# Importing general utils, which is situated in parent utils package
# . --> Means same package, .. -> one level up, and so on
from ..general import generalUtils

def chat_utils():
    generalUtils()
    print("Chat Utils...")

# Similarly we can import something from boards_utils as well
# from ..board_utils.board import get_board
# get_board()
