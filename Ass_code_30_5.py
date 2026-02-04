import os
import sys

def FileCopy(FileName,word):

    Ret = False
    Ret = os.path.exists(FileName)

    if (Ret == False):
        print(f"{FileName} does not exists ! ")
        return
    
    fobj = open(FileName,"r")
    Data = fobj.read()

    Count = Data.count(word)
   
    if Count > 0:
        print(f"{word} is present")
    else:
        print(f"{word} is not present")
        return
    fobj.close()

    
    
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
    print("------------------- END OF APPLICATION -------------------")
    print(Border)

if __name__ == "__main__":
    main()