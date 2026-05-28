def q_89():
    def gerador(palavra, borda):
        if borda == 1:
            print("+-------=======------+")
            print(palavra)
            print("+-------=======------+")
        
        elif borda == 2:
            print("~~~~~~~~:::::::~~~~~~~")
            print(palavra)
            print("~~~~~~~~:::::::~~~~~~~")
        
        else:
            print("<<<<<<<------->>>>>>>")
            print(palavra)
            print("<<<<<<<------->>>>>>>")