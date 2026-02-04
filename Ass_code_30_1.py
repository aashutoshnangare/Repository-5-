import os
import sys

def Countlines(FileName):

    Ret = False
    Ret = os.path.exists(FileName)

    if (Ret == False):
        print(f"{FileName} does not exists ! ")
        return
    
    fobj = open(FileName,"r") 

    Count = 0
    for lines in fobj:
        Count = Count + 1

    print(f"Total Number of Lines in {FileName} are : {Count}")

    fobj.close()

    
    
def main():
    Border = "-"*57
    print(Border)
    print("---------------- Marvellous FileDisplay -----------------")
    print(Border)

    if(len(sys.argv) != 2):
        print("Invalid Number Of Arguments !")
        print("Please Specify File Name ")
        return

    Countlines(sys.argv[1])

    print(Border)
    print("------------------- END OF APPLICATION -------------------")
    print(Border)

if __name__ == "__main__":
    main()