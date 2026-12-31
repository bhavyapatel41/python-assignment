with open("data.txt", "r") as file:
    total=0
    count=0
    for line in file:
        if line.strip !="":
            total+=int(line.strip())
            count+=1
        else:
            print("no marks available")



with open("output.txt", "w") as file:
    file.write(f"Total : {total}\navg : {total/count}")


