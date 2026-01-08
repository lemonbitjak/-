import ctypes
import tkinter as tk
from tkinter import messagebox
import random
import time
import itertools

ctypes.windll.shcore.SetProcessDpiAwareness(1)                # 화면 비율 맞춰주는 코드

게임화면 = tk.Tk()
게임화면.title("야구 게임")
게임화면.geometry("1920x1080")

canvas = tk.Canvas(게임화면, width=1920, height=1080, bg="white")
canvas.pack()

canvas.create_line(960, 0, 960, 1080, width = 4)                         #중앙선
canvas.create_line(0, 160, 1920, 160, width = 4)                         #구분선

canvas.create_rectangle(20, 90, 70, 140, fill = "lightgrey", width = 0) 
canvas.create_rectangle(90, 90, 140, 140, fill = "lightgrey", width = 0) # 컴퓨터의 지정 숫자박스
canvas.create_rectangle(160, 90, 210, 140, fill = "lightgrey", width = 0)

canvas.create_rectangle(980, 90, 1030, 140, fill = "lightgrey", width = 0) 
canvas.create_rectangle(1050, 90, 1100, 140, fill = "lightgrey", width = 0) # 나의 지정 숫자박스
canvas.create_rectangle(1120, 90, 1170, 140, fill = "lightgrey", width = 0) 


computerName = tk.Label(게임화면, text = '컴퓨터', font = ('맑은 고딕', 15))       # 이름표
computerName.place(x = 20, y = 20, width = 100, height = 50)

userName = tk.Label(게임화면, text = '나', font = ('맑은 고딕', 15))          # 이름표
userName.place(x = 980, y = 20, width = 100, height = 50)


computerSecretnumber1st = tk.Label(게임화면, text = "?", font = ('맑은 고딕', 15))          # 컴퓨터의 미지수
computerSecretnumber1st.place(x = 20, y = 90, width = 50, height = 50)

computerSecretnumber2nd= tk.Label(게임화면, text = "?", font = ('맑은 고딕', 15))          # 컴퓨터의 미지수
computerSecretnumber2nd.place(x = 90, y = 90, width = 50, height = 50)

computerSecretnumber3rd = tk.Label(게임화면, text = "?", font = ('맑은 고딕', 15))          # 컴퓨터의 미지수
computerSecretnumber3rd.place(x = 160, y = 90, width = 50, height = 50)

computernumber = random.sample(range(0, 10, 1), 3)              # 컴퓨터 숫자                       

userSecretnumber1st = tk.Label(게임화면, text = "", font = ('맑은 고딕', 15))          # 나의 지정 숫자
userSecretnumber1st.place(x = 980, y = 90, width = 50, height = 50)

userSecretnumber2nd= tk.Label(게임화면, text = "", font = ('맑은 고딕', 15))          # 나의 지정 숫자
userSecretnumber2nd.place(x = 1050, y = 90, width = 50, height = 50)

userSecretnumber3rd = tk.Label(게임화면, text = "", font = ('맑은 고딕', 15))          # 나의 지정 숫자
userSecretnumber3rd.place(x = 1120, y = 90, width = 50, height = 50)

example = tk.Label(게임화면, text = "(ex. 1, 2, 3)", font = ("맑은 고딕", 10))         # 입력 예시
example.place(x = 1565, y = 100)

#------------------------------------------------------------------------------------------------------

userNumberinput = tk.Entry(게임화면, width = 30)
userNumberinput.place(x = 1230, y = 102)                                               # 나의 숫자 입력란
canvas.create_rectangle(1220, 90, 1535, 140, fill = "lightgrey", width = 0)

usernumber = []

def userNumberbutton_command():
    global usernumber
    usernumber.clear()
    for Number in userNumberinput.get().split(','):
        usernumber.append(int(Number))
        
    userSecretnumber1st.config(text=usernumber[0])                   
    userSecretnumber2nd.config(text=usernumber[1])               # 나의 숫자 입력 받은 후 공백칸 채우기
    userSecretnumber3rd.config(text=usernumber[2])

    userNumberbutton.config(state="disabled")                    # 나의 숫자 입력 불가 설정
    userNumberinput.config(state="disabled")
    
    userAnalysisbutton.config(state="normal")                    # 나의 분석 입력란 활성화
    userAnalysisinput.config(state="normal")

    
userNumberbutton = tk.Button(게임화면, text = "입력", command = userNumberbutton_command)           # 나의 숫자 입력버튼
userNumberbutton.place(x = 1485, y = 98)

#----------------------------------------------------------------------------------------------------

userAnalysisinput = tk.Entry(게임화면, width = 30)
userAnalysisinput.place(x = 635, y = 102)                                               # 컴퓨터 숫자 맞추기용 숫자 입력란
canvas.create_rectangle(625, 90, 940, 140, fill = "lightgrey", width = 0)
userAnalysisinput.config(state="disabled")

userAnalysisnumber = []

def userAnalysisbutton_command():
    global usernumber
    userAnalysisnumber = []
    for Number1 in userAnalysisinput.get().split(','):
        userAnalysisnumber.append(int(Number1))
        
    UQmanage.userQuestionbox()
    
    UQmanage.question0.config(text=userAnalysisnumber[0])   
    UQmanage.question1.config(text=userAnalysisnumber[1])
    UQmanage.question2.config(text=userAnalysisnumber[2])


    숫자판정_UC.판정()

    userAnalysisbutton.config(state = "disabled")
    userAnalysisinput.config(state = "disabled")

    CQmanage.comQuestionbox()

    def luck():
        if 총합 < 3 :
            attack.baseattack()

        else:
            attack.make_guess()
            attack.show_guess()
        
    luck()        

    

    
    def restart():
        userAnalysisbutton.config(state = "normal")
        userAnalysisinput.config(state = "normal")    

    게임화면.after(2400, restart)
    

userAnalysisbutton = tk.Button(게임화면, text = "입력", command = userAnalysisbutton_command)
userAnalysisbutton.place(x = 890, y = 98)
userAnalysisbutton.config(state="disabled")

#---------------------------------------------------------------------------------------------------------

class userQuestionBoxmanage:
    def __init__(self, 게임화면):
        self.게임화면 = 게임화면
        self.UQvariable = 0
        
    def userQuestionbox(self):
        self.question0 = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
        self.question0.place(x=20, y=self.UQvariable*70 + 180, width=50, height=50)
        self.question1 = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
        self.question1.place(x=90, y=self.UQvariable*70 + 180, width=50, height=50)
        self.question2 = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
        self.question2.place(x=160, y=self.UQvariable*70 + 180, width=50, height=50)
        self.answer0 = tk.Label(self.게임화면, text="", font = ("맑은 고딕", 15))
        self.answer0.place(x =625, y = self.UQvariable*70 + 180, width = 315, height = 50)
        self.UQvariable += 1


UQmanage = userQuestionBoxmanage(게임화면)


#for i in range(20, 161, 70):
            #self.question = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
            #self.question.place(x = i, y = self.Qvariable*70 + 180, width = 50, height = 50)
            
            #self.answer = tk.Label(self.게임화면, text="", font = ("맑은 고딕", 15))
            #self.answer.place(x = 625, y = self.Qvariable*70 + 180, width = 50, height = 50)
            #self.Qvariable += 1
        

class comQuestionBoxmanage:
    def __init__(self, 게임화면):
        self.게임화면 = 게임화면
        self.CQvariable = 0
        
    def comQuestionbox(self):
        self.question3 = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
        self.question3.place(x=980, y=self.CQvariable*70 + 180, width=50, height=50)
        self.question4 = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
        self.question4.place(x=1050, y=self.CQvariable*70 + 180, width=50, height=50)
        self.question5 = tk.Label(self.게임화면, text="", font=('맑은 고딕', 15))
        self.question5.place(x=1120, y=self.CQvariable*70 + 180, width=50, height=50)
        self.answer1 = tk.Label(self.게임화면, text="", font = ("맑은 고딕", 15))
        self.answer1.place(x =1220, y = self.CQvariable*70 + 180, width = 315, height = 50)
        self.CQvariable += 1

        
CQmanage = comQuestionBoxmanage(게임화면)

#------------------------------------------------------------------------------------------------------------------

class 숫자대조_UC:
    def __init__(self, computernumber, UQmanage):
        self.computernumber = computernumber
        self.UQmanage = UQmanage
        
    def 판정(self):
        self.스트라이크 = 0
        self.볼 = 0
        
        user = [int(UQmanage.question0.cget("text")), int(UQmanage.question1.cget("text")), int(UQmanage.question2.cget("text"))]

        for i in range(3):
            if user[i] == self.computernumber[i]:
                self.스트라이크 = self.스트라이크 + 1
                
            elif user[i] in self.computernumber:
                self.볼 = self.볼 + 1
            
        S = self.스트라이크    
        B = self.볼

        if (S > 0 and S < 3) or B>0:
            UQmanage.answer0.config(text="{}S {}B".format(S, B))
        else:
            UQmanage.answer0.config(text="아웃")
                         
        if self.스트라이크 == 3:
            UQmanage.answer0.config(text="홈런")
            messagebox.showinfo("게임 종료", "당신의 승리입니다.")
            게임화면.after(500, 게임화면.destroy)

        
       
숫자판정_UC = 숫자대조_UC(computernumber, UQmanage)


총합 = 0

class 숫자대조_CU:
    def __init__(self, CQmanage):
        self.CQmanage = CQmanage
        
        self.Step = 0
        
    def 판정(self):
        self.스트라이크 = 0
        self.볼 = 0
        global 총합
        global usernumber
        
        com = [int(CQmanage.question3.cget("text")), int(CQmanage.question4.cget("text")), int(CQmanage.question5.cget("text"))]

        for k in range(3):
            if com[k] == usernumber[k]:
                self.스트라이크 = self.스트라이크 + 1
                
            elif com[k] != usernumber[k] and com[k] in usernumber:
                self.볼 = self.볼 + 1
            
        S = self.스트라이크    
        B = self.볼


        if (S > 0 and S < 3) or B>0:
            CQmanage.answer1.config(text="{}S {}B".format(S, B))
            총합 += S + B
            if 총합 <= 3:
                for q in [CQmanage.question3, CQmanage.question4, CQmanage.question5]:
                    v = int(q.cget("text"))
                    if v not in memo:
                        memo.append(v)

        else:
            CQmanage.answer1.config(text="아웃")
        
        if 총합 >= 3 and S < 3:
            attack.filter_candidates(S, B)   

                         
        if self.스트라이크 == 3:
            CQmanage.answer1.config(text="홈런")
            messagebox.showinfo("게임 종료", "당신의 패배입니다.")
            게임화면.after(500, 게임화면.destroy)
 
             
        
       
숫자판정_CU = 숫자대조_CU(CQmanage)

#-----------------------------------------------------------------------------------------------------------------

memo = []


class computerlogic:
    def __init__(self, memo):
        self.computerAttackbase = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
        self.추리1 = []
        self.추리2 = []
        self.추리3 = []
        self.memo = memo
        self.CLvariable = 0
        self.candidates = []
        self.current_guess = None



    def computerlv1(self):
        self.추리1 = random.sample(range(0, 10, 1), 3)
        mid1 = list(set(self.computerAttackbase) - set(self.추리1))
        self.추리2 = random.sample(mid1, 3)
        mid2 = list(set(mid1) - set(self.추리2))
        self.추리3 = random.sample(mid2, 3)
        self.final = list(set(mid2) - set(self.추리3))

    def computerlv2(self):
        CQmanage.question3.config(text=self.추리1[0])
        CQmanage.question4.config(text=self.추리1[1])
        CQmanage.question5.config(text=self.추리1[2])
        self.CLvariable += 1
        게임화면.after(1200, 숫자판정_CU.판정)

    def computerlv3(self):
        CQmanage.question3.config(text=self.추리2[0])
        CQmanage.question4.config(text=self.추리2[1])
        CQmanage.question5.config(text=self.추리2[2])
        self.CLvariable += 1  
        게임화면.after(1200, 숫자판정_CU.판정)  

    def computerlv4(self):
        global 총합
        CQmanage.question3.config(text=self.추리3[0])
        CQmanage.question4.config(text=self.추리3[1])
        CQmanage.question5.config(text=self.추리3[2]) 
        게임화면.after(1200, 숫자판정_CU.판정)   
        if 총합 == 2 and len(self.final) == 1:
            self.memo.append(self.final[0])  
            총합 += 1   
    
    def baseattack(self):
        global 총합

        if self.CLvariable == 0:
            self.computerlv1()
            게임화면.after(1200, self.computerlv2)
            return

            
        if self.CLvariable == 1:    
            게임화면.after(1200, self.computerlv3)
            return


        if self.CLvariable == 2:    
            게임화면.after(1200, self.computerlv4)
                                   
            
    def make_guess(self):
        if not self.candidates:
            self.candidates = list(itertools.permutations(memo, 3))
        
        self.current_guess = random.choice(self.candidates)
        return self.current_guess
    
    def show_guess(self):
        g = self.current_guess
        CQmanage.question3.config(text=g[0])
        CQmanage.question4.config(text=g[1])
        CQmanage.question5.config(text=g[2])

        게임화면.after(1200, 숫자판정_CU.판정)

    def filter_candidates(self, strike, ball):
        new_candidates = []

        for cand in self.candidates:
            s = 0
            b = 0

            for i in range(3):
                if cand[i] == self.current_guess[i]:
                    s += 1
                elif cand[i] != self.current_guess[i] and self.current_guess[i] in cand:
                    b += 1

            if s == strike and b == ball:
                new_candidates.append(cand)

        self.candidates = new_candidates
    

attack = computerlogic(memo)

#-------------------------------------------------------------------------------------------------------------

게임화면.mainloop() 