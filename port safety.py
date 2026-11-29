while True:
    sw = input("port or want to quit type 'q':")
    if sw == "q":
        print("bye bye!")
        break
    try:
        sq=int(sw)
        if sq < 80:
            print("this port might be dangeros for your safety")
        else:
            print("thanks for using:", sw)
            break
    except ValueError:
        print("only nummbers")
