while(True):
    print("MENU :")
    print("============== TO DO LIST =================")
    print("1.Add Task\n" \
    "2.View Tasks\n" \
    "3.Mark Task Done\n" \
    "4.Remove Task\n" \
    "5.Exit")
    print("===========================================")
    choice=input("Enter your choice(1,2,3,4,5) :")

#add task
    if(choice=="1"):
        f=open("task.txt","+r")
        l=f.readlines()
        f.close()
        f=open("task.txt","+a")
        n=int(input("How Many Task You Want To Add:"))
        for i in range(0,n):
            taskname=input(f"Enter Your Task {i+1} Name :")
            k=len(l)+1
            h=str(k)+"."
            l.append(taskname)
            f.write(h)
            f.write(taskname)
            f.write("[penting]\n")
        f.close()
        print("Task Added !")

#view task
    elif(choice=="2"):
        f=open("task.txt","r")
        print(f.read())
        f.close()
        print("Display Successfully !")


#mark task done
    elif(choice=="3"):
        f=open("task.txt","r")
        l=f.readlines()
        f.close()
        
        mark=int(input("Choose The Correct task No :"))
        
        if(mark==0 or mark>len(l)):
            print("Inavlid Choice !")
        else:
            a=l[mark-1]
            if "penting" not in a:
                print("It's Already Done")
        
            else:
                m=a.find("penting")
                o=a.split("[")
                o.pop(1)
                a=o[0]+"[Done]\n"
                mar=mark-1
                f=open("task.txt","w")
                for j in range(0,len(l)):
                    if (mar)==j:
                        l.pop(mar)
                        l.insert(mar,a)
                    
                    #if(mar+1)==j or (mar-1)==j:
                    #    f.write("\n")
                    f.write(l[j])
                f.close()
                print("Mark As done")

#delete task
    elif(choice=="4"):
        f=open("task.txt","r")
        lst=f.readlines()
        f.close()
        task_no=int(input("Enter task no :"))
        if(task_no<0 or task_no>len(lst)):
            print("Inavlid Choice !")
        else:
            a1=lst[task_no-1]
            h=[]
            for i in range(0,len(lst)):
                if(lst[i]==a1):
                    b2=1+2
                else:
                    a2=lst[i]
                    li=a2.split(".")
                    li.pop(0)
                    a2=li[0]
                    h.append(a2)
            f=open("task.txt","w")
            for j in range(0,len(h)):
                a4=str(j+1)
                a4=a4+"."
                f.write(a4)
                m2=h[j]
                f.write(m2)
            f.close()
            
#exit task
    elif(choice=="5"):
        print("============Exited Succesfully !===========")
        break

    else:
        print("Invalid Choice")