import json
import os

# 让数据文件跟着脚本走，而不是跟着运行目录走
base_dir = os.path.dirname(__file__)              # main.py 所在的文件夹
file_path = os.path.join(base_dir, "students1.json")

students1=[]
class Student:
    def __init__(self,name,age,score):
        self.name=name
        self.age=age
        self.score=score
    def dict(self):
        return{
            "name":self.name,
            "age":self.age,
            "score":self.score}

# 程序启动时，一次性读取之前保存的学生
try:
    with open(file_path,"r",encoding="utf-8") as f:
        data=json.load(f)
        for d in data:
            new_students=Student(d["name"],d["age"],d["score"])
            students1.append(new_students)
except FileNotFoundError:
    pass

while True:

    print("=====学生管理系统======")
    print("1.添加学生")
    print("2查看所有学生")
    print("3查询学生")
    print("4删除学生")
    print("5统计平均成绩")
    print("0保存并退出")
    print("======================")
    try:
        s=int(input("请输入你的选择"))
    except ValueError:
        print("请输入数字")
        continue

    if s==0:
        with open(file_path,"w",encoding="utf-8") as f:
                    json.dump([s.dict() for s in students1], f, ensure_ascii=False, indent=2)
                    break
        print
    elif s==1:
        while True:
            new_name=input("请输入新同学名字：")
            if new_name=="exit":
                break
            def get_age():
                while True:
                    try:
                        new_age=int(input("请输入年龄："))
                        if new_age>0:
                            return new_age
                            
                        else:

                            print("请输入正确的年龄")
                        
                    except ValueError:
                        print("输入错误，请重新输入")
            new_age=get_age() 

            def get_score():
                while True:
                    try:
                        new_score=float(input("请输入成绩"))
                        if 100>=new_score>=0:
                            return new_score
                        else:
                            print("输入正确的成绩")
                    except ValueError:
                        print("输入正确的格式")
            new_score=get_score()
                        

            new_student=Student(new_name,new_age,new_score)
            students1.append(new_student)
            
    elif s==2:
        if len(students1)==0:
            print("没有学生")
        else:
            for s in students1:
                print(s.name,s.age,s.score)
    elif s==3:
        name_id=input("请输入你要查找的学生姓名：")
        found=False
        for s in students1:
            if s.name==name_id:
                found=True
                print(s.name,s.age,s.score)
                break
            if not found:   # 如果 found 还是 False（一直没找到）
                print("没有这个学生")
    elif s==4:
        name_id=input("请输入你要删除的学生姓名")
        found=False
        for s in students1:
            if s.name==name_id:
                found=True
                students1.remove(s)
                print("删除成功")
                break
        if not found:
            print("没有这个人")
    elif s==5:
        
            if len(students1)==0:
                print("不存在")
            else:
                a=0
                for s in students1:
                    a+=int(s.score)
                    avg=a/len(students1)
                print(f"学生的平均成绩是,{avg:.2f}")
    


    else:
        print("无效选择，重新打印菜单")
           