import random
from colorama import Fore, Style
# 导入 colorama 模块，用于后续着色
def play_game():
# 1. 设置三个盒子，其中一个有大奖（列表List)
    boxes=[10,20,500]
    random.shuffle(boxes)
    # 2．找出大奖（500）在列表中的位置（变量Variable)
    prize_location = boxes.index(500)
    
    print("===------")
    print("欢迎来到三盒游戏！")
    print("三个盒子后面藏着"+Fore.YELLOW+"$500 大奖！"+ Style.RESET_ALL)
    print(" [ 盒子1] [盒子2] [盒子3]")
    
    #3．接收用户的选择
    choice_text = input("请选择一个盒子(1,2,或3):")
    #将用户的文本输入转换为数字，并减去 1 （因为列表从 0 开始计数）
    player_choice = int(choice_text) - 1
    #4．核心逻辑：判断是否猜对 （条件判断If/Else)
    if player_choice == prize_location:
        print(Fore.GREEN + "恭喜！你找到了 $500 大奖！"+ Style.RESET_ALL)
    else:
        # 这里使用 prize_location 来显示正确答案的金额，以保证逻辑正确性
        print(Fore.RED + "很遗憾，你猜错了。我心里想的数字是：$"+ str(boxes[prize_location]) +"。"+
    Style.RESET_ALL)
    # 5．揭示所有盒子内容（循环Loop)
    print("让我们看看所有盒子里面有什么….")
    #for 循环用于重复执行一段代码
    for i in range(3):
    # f-string 格式化输出
        print(f"盒子{i+1} 里面是 ${boxes[i]}")
#6．游戏主循环：让游戏可以重复玩 （无限循环while)
while True:
    play_game()# 调用函数执行一轮游戏
    play_again = input("还想再玩一次吗？ (yes/no): ")
    if play_again != "yes":
        break # 退出无限循环

print("thanks")