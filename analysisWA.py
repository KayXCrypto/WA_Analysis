from bot import main as bot_main
from Copy import copy
from delete import delete

def run_logic(): # Tạo hàm để file chính gọi vào
    result = bot_main()
    if result == "Fill Success":
        copy()
        delete()
        print("Done!")
    else:
        print("Check again")
        
run_logic()