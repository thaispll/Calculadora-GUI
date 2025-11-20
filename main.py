from tkinter import *

expressao = "" #guarda cadeia de caracteres "12+5*3"

def pressionar(tecla): 
    global expressao
    expressao += str(tecla)
    visor.set(expressao) #atualizar o visor

def calcular():
    global expressao
    try:
        resultado = str(eval(expressao)) #interpreta string como expressão python e faz o cálculo
        visor.set(resultado)
        expressao = ""
    except:
        visor.set("erro")
        expressao = " " 

def limpar():
    global expressao
    expressao = ""
    visor.set("")

if __name__ == "__main__":
    root = Tk()
    root.title("Calculadora Simples")
    root.geometry("320x280")
    root.configure(bg="#d0f0c0")
    root.resizable(False, False)

    visor = StringVar()
    entrada = Entry(root, textvariable=visor, font=("Helvetica", 20), bd= 5, 
                    relief=SUNKEN, justify='right', state='readonly', 
                    readonlybackground="white", fg="black")
    entrada.grid(row=0, column=0, columnspan=4, padx=10, sticky="we")
    parametros_botoes = {'font': ("Helvetica", 14), 'height': 2, 'width': 5, 'bg': '#ff4d4d', 'fg': 'black', 'bd': 3, 'relief': RAISED}

    botoes = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
        ('0', 4, 0), ('.', 4, 1), ('Limpar', 4, 2), ('+', 4, 3),
        ('=', 5, 0, 4)
    ]

    for botao in botoes:
        texto = botao[0]
        linha = botao[1]
        coluna = botao[2]
        colspan = botao[3] if len(botao) == 4 else 1

        if texto == 'Limpar':
            acao = limpar
        elif texto == '=':
            acao = calcular
        else:
            acao = lambda x=texto: pressionar(x)

        b = Button(root, text=texto, command=acao, **parametros_botoes)
        b.grid(row=linha, column=coluna, columnspan=colspan, padx=5, pady=5, sticky="nsew")

    for i in range(6):
        root.grid_rowconfigure(i, weight=1)
    for j in range(4):
        root.grid_columnconfigure(j, weight=1)

    root.mainloop()
