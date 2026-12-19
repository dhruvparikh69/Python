try:
    f = open("demofile.txt")
    try:
        f.write("Lorum lpsum")
    except:
        print("Something went wrong whle writing then file")
    finally:
        f.close()
except:
    print("Something went wrong while opening the file")