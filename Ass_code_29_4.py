import os
import sys

def FileCopy(FileName1,FileName2):

    Ret = False
    Ret = os.path.exists(FileName1)


    if (Ret == False):
        print(f"{FileName1} does not exists ! ")
        return
    
    Ret = False
    Ret = os.path.exists(FileName2)
    
    if (Ret == False):
        print(f"{FileName2} does not exists ! ")
        return
    
    fobj = open(FileName1,"r")
    Data = fobj.read(100)
    print(f"Data from File {FileName1} is :\n{Data}")
    
    fobj2 = open(FileName2,"r")
    Data1 = fobj2.read(100)
    print(f"Data from File {FileName2} is :\n{Data1}")

    if (Data == Data1):
        print("Sucess")
        print(f"{FileName1} and {FileName2} has same content")

    else:
        print("Failure")
        print(f"{FileName1} and {FileName2} does not have same content")
        

    fobj.close()
    fobj2.close()
    
    
def main():
    Border = "-"*57
    print(Border)
    print("---------------- Marvellous FileDisplay -----------------")
    print(Border)

    if(len(sys.argv) != 3):
        print("Invalid Number Of Arguments !")
        print("Please Specify File Name ")
        return

    FileCopy(sys.argv[1],sys.argv[2])

    print(Border)
    print("------------------- END OF APPLICATION ------------------")
    print(Border)

if __name__ == "__main__":
    main()