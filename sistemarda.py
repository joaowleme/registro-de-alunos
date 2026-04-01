
from tkinter.ttk import *
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog as fd
from PIL import ImageTk, Image
from tkcalendar import Calendar, DateEntry
from datetime import date
from database import *


co0 = "#2e2d2b"  
co1 = "#feffff"  
co2 = "#e5e5e5"  
co3 = "#00a095"  
co4 = "#403d3d"   
co6 = "#003452"  
janela = Tk()
janela.title("")
janela.geometry('810x535')
janela.configure(background=co1)
janela.resizable(width=FALSE, height=FALSE)

style = Style(janela)
style.theme_use("clam")


frame_logo = Frame(janela, width=850, height=52, bg=co6)
frame_logo.grid(row=0, column=0, pady=0, padx=0, sticky=NSEW, columnspan=5)

frame_botoes = Frame(janela, width=100, height=200, bg=co1, relief=RAISED)
frame_botoes.grid(row=1, column=0, pady=1, padx=0, sticky=NSEW)

frame_detalhes = Frame(janela, width=800, height=100, bg=co1, relief=SOLID)
frame_detalhes.grid(row=1, column=1, pady=1, padx=10, sticky=NSEW)

frame_tabela = Frame(janela, width=850, height=200, bg=co1)
frame_tabela.grid(row=3, column=0, pady=0, padx=10, sticky=NSEW, columnspan=5)


global imagem, imagem_string, l_imagem

import os

caminho_logo = os.path.join(os.path.dirname(__file__), 'logo.png')

app_lg = Image.open(caminho_logo)
app_lg = app_lg.resize((50,50))
app_lg = ImageTk.PhotoImage(app_lg)
app_logo = Label(frame_logo, image=app_lg, text=" Sistema de Registro de Alunos", width=850, compound=LEFT, anchor=NW, font=('Verdana 15'), bg=co6, fg=co1)
app_logo.place(x=5, y=0)


							# caminho para a logo da interface
imagem  = Image.open(caminho_logo)
imagem = imagem.resize((130, 130))
imagem = ImageTk.PhotoImage(imagem)

l_imagem = Label(frame_detalhes, image=imagem,bg=co1, fg=co4 )
l_imagem.place(x=390, y=10)



						# função criar foi definida aqui
def adicinar():
	global imagem, imagem_string, l_imagem

	# obtendo os valores
	nome = e_nome.get()
	email = e_email.get()
	tel = e_tel.get()
	sexo = c_sexo.get()
	data = data_nascimento.get()
	endereco = e_endereco.get()
	curso = c_curso.get()
	img = imagem_string

	lista = [nome,email,tel, sexo, data, endereco, curso, img]

								# verifica quando algum campo esteja vazio
	for i in lista:
		if i=='':
			messagebox.showerror('Erro', 'Preencha todos os campos')
			return

	
	registration_system.register_student(lista)

					#após adicionar o aluno, os campos de entrada são limpos
	e_nome.delete(0,END)
	e_email.delete(0,END)
	e_tel.delete(0,END)
	c_sexo.delete(0,END)
	data_nascimento.delete(0,END)
	e_endereco.delete(0,END)
	c_curso.delete(0,END)

	
	mostrar_alunos()


					# função procurar
def procurar():
	global imagem, imagem_string, l_imagem

					# obtendo o id
	id_aluno = int(e_procurar.get())

	
	dados = registration_system.search_student(id_aluno)

	
	e_nome.delete(0,END)
	e_email.delete(0,END)
	e_tel.delete(0,END)
	c_sexo.delete(0,END)
	data_nascimento.delete(0,END)
	e_endereco.delete(0,END)
	c_curso.delete(0,END)

								# inserindo os valores
	e_nome.insert(END,dados[1])
	e_email.insert(END,dados[2])
	e_tel.insert(END,dados[3])
	c_sexo.insert(END,dados[4])
	data_nascimento.insert(END,dados[5])
	e_endereco.insert(END,dados[6])
	c_curso.insert(END,dados[7])
	# img = imagem_string

	imagem = dados[8]
	imagem_string = imagem

	
	imagem  = Image.open(imagem)
	imagem = imagem.resize((130, 130))
	imagem = ImageTk.PhotoImage(imagem)

	l_imagem = Label(frame_detalhes, image=imagem,bg=co1, fg=co4 )
	l_imagem.place(x=390, y=10)


				# funcao atualizar começa aqui
def atualizar():
	global imagem, imagem_string, l_imagem

	
	id_aluno = int(e_procurar.get())

	# obtendo os valores
	nome = e_nome.get()
	email = e_email.get()
	tel = e_tel.get()
	sexo = c_sexo.get()
	data = data_nascimento.get()
	endereco = e_endereco.get()
	curso = c_curso.get()
	img = imagem_string

	lista = [nome,email,tel, sexo, data, endereco, curso, img, id_aluno]

	
	for i in lista:
		if i=='':
			messagebox.showerror('Erro', 'Preencha todos os campos')
			return

	
	registration_system.update_student(lista)

	
	e_nome.delete(0,END)
	e_email.delete(0,END)
	e_tel.delete(0,END)
	c_sexo.delete(0,END)
	data_nascimento.delete(0,END)
	e_endereco.delete(0,END)
	c_curso.delete(0,END)


	imagem  = Image.open('logo.png')
	imagem = imagem.resize((130, 130))
	imagem = ImageTk.PhotoImage(imagem)

	l_imagem = Label(frame_detalhes, image=imagem,bg=co1, fg=co4 )
	l_imagem.place(x=390, y=10)

	
	mostrar_alunos()



					# função deletar começa aqui
def deletar():
	global imagem, imagem_string, l_imagem

	
	id_aluno = int(e_procurar.get())

	
	registration_system.delete_student(id_aluno)

	
	e_nome.delete(0,END)
	e_email.delete(0,END)
	e_tel.delete(0,END)
	c_sexo.delete(0,END)
	data_nascimento.delete(0,END)
	e_endereco.delete(0,END)
	c_curso.delete(0,END)

	e_procurar.delete(0,END)

	
	imagem  = Image.open('logo.png')
	imagem = imagem.resize((130, 130))
	imagem = ImageTk.PhotoImage(imagem)

	l_imagem = Label(frame_detalhes, image=imagem,bg=co1, fg=co4 )
	l_imagem.place(x=390, y=10)

	
	mostrar_alunos()





l_nome = Label(frame_detalhes, text="Nome *", height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_nome.place(x=4, y=10)
e_nome = Entry(frame_detalhes, width=30, justify='left', relief='solid')
e_nome.place(x=7, y=40)

l_email = Label(frame_detalhes, text="Email *", height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_email.place(x=4, y=70)
e_email = Entry(frame_detalhes, width=30, justify='left', relief='solid')
e_email.place(x=7, y=100)

l_tel = Label(frame_detalhes, text="Telefone *", height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_tel.place(x=4, y=130)
e_tel = Entry(frame_detalhes, width=15, justify='left', relief='solid')
e_tel.place(x=7, y=160)

# selecao de sexo
l_sexo = Label(frame_detalhes, text="Sexo *", height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_sexo.place(x=127, y=130)
c_sexo = ttk.Combobox(frame_detalhes, width=7, font=('Ivy 8 bold'), justify='center')
c_sexo['values'] = ('M','F')
c_sexo.place(x=130, y=160)

l_data_nascimento = Label(frame_detalhes, text="Data de nascimento *", height=1,anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_data_nascimento.place(x=220, y=10)
data_nascimento = DateEntry(frame_detalhes, width=18, justify='center', background='darkblue', foreground='white', borderwidth=2, year=2023)
data_nascimento.place(x=224, y=40)

l_endereco = Label(frame_detalhes, text="Endereço *", height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_endereco.place(x=220, y=70)
e_endereco = Entry(frame_detalhes, width=20, justify='left', relief='solid')
e_endereco.place(x=224, y=100)


cursos = ['Engenharia', 'Medicina', 'Sociais', 'Direito', 'Administração', 'Arquitetura', 'Design', 'Informática', 'Matemática', 'Física', 'Química', 'Biologia', 'Psicologia', 'Pedagogia', 'Enfermagem', 'Farmácia', 'Filosofia', 'História', 'Geografia', 'Letras', 'Segurança da Informação']
curso = []

for i in cursos:
	curso.append(i)

l_curso = Label(frame_detalhes, text="Curso *", height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_curso.place(x=220, y=130)
c_curso = ttk.Combobox(frame_detalhes, width=20, font=('Ivy 8 bold'))
c_curso['values'] = (curso)
c_curso.place(x=224, y=160)




def escolher_imagem():
	global imagem, imagem_string, l_imagem

	imagem = fd.askopenfilename()
	imagem_string = imagem

	
	imagem = Image.open(imagem)
	imagem = imagem.resize((130,130))
	imagem = ImageTk.PhotoImage(imagem)
	l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
	l_imagem.place(x=390, y=10)

	botao_carregar['text'] = 'Trocar de foto'

botao_carregar = Button(frame_detalhes, command=escolher_imagem, text="Carregar Foto".upper(), width=20, compound=CENTER, anchor=CENTER, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co1, fg=co0)
botao_carregar.place(x=390, y=160)



def mostrar_alunos():

	
	lista_cbc = ['id','Nome','email',  'Telefone','sexo','Data', 'Endereço','Curso']

	
	df_list = registration_system.view_all_students()

	global tree_curso

	tree_aluno = ttk.Treeview(frame_tabela, selectmode="extended",columns=lista_cbc, show="headings")

	# vertical scrollbar
	vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree_aluno.yview)
	# horizontal scrollbar
	hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=tree_aluno.xview)

	tree_aluno.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
	tree_aluno.grid(column=0, row=1, sticky='nsew')
	vsb.grid(column=1, row=1, sticky='ns')
	hsb.grid(column=0, row=2, sticky='ew')
	frame_tabela.grid_rowconfigure(0, weight=12)

	hd=["nw","nw","nw","center","center","center","center","center","center"]
	h=[40,150,150,70,70,70,120,100,100]
	n=0

	for col in lista_cbc:
		tree_aluno.heading(col, text=col.title(), anchor=NW)
		# adjust the column's width to the header string
		tree_aluno.column(col, width=h[n],anchor=hd[n])

		n+=1

	for item in df_list:
		tree_aluno.insert('', 'end', values=item)



						# aqui o frame de procura

frame_procurar = Frame(frame_botoes, width=40, height=50, bg=co1, relief=RAISED)
frame_procurar.grid(row=0, column=0, pady=10, padx=10, sticky=NSEW)

l_nome = Label(frame_procurar, text="Procurar aluno [ Entra ID ]", height=1,anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_nome.grid(row=0, column=0, pady=10, padx=0, sticky=NSEW)
e_procurar = Entry(frame_procurar, width=5, justify='center',relief="solid",font=('Ivy 10'))
e_procurar.grid(row=1, column=0, pady=10, padx=0, sticky=NSEW)

botao_procurar = Button(frame_procurar,command=procurar, anchor=CENTER, text="Procurar", width=9, overrelief=RIDGE,  font=('ivy 7 bold'),bg=co1, fg=co0 )
botao_procurar.grid(row=1, column=1, pady=10, padx=0, sticky=NSEW)


caminho_add = os.path.join(os.path.dirname(__file__), 'add.png')
app_img_adicionar = Image.open(caminho_add)
app_img_adicionar = app_img_adicionar.resize((25,25))
app_img_adicionar = ImageTk.PhotoImage(app_img_adicionar)
app_adicionar = Button(frame_botoes, command=adicinar, image=app_img_adicionar, text=" Adicionar", width=100, compound=LEFT, relief=GROOVE, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
app_adicionar.grid(row=1, column=0, pady=5, padx=10, sticky=NSEW)

caminho_update = os.path.join(os.path.dirname(__file__), 'update.png')
app_img_atualizar = Image.open(caminho_update)
app_img_atualizar = app_img_atualizar.resize((25,25))
app_img_atualizar = ImageTk.PhotoImage(app_img_atualizar)
app_atualizar = Button(frame_botoes,command=atualizar, image=app_img_atualizar, text=" Atualizar", width=100, compound=LEFT, relief=GROOVE, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
app_atualizar.grid(row=2, column=0, pady=5, padx=10, sticky=NSEW)


caminho_delete = os.path.join(os.path.dirname(__file__), 'delete.png')
app_img_deletar = Image.open(caminho_delete)
app_img_deletar = app_img_deletar.resize((25,25))
app_img_deletar = ImageTk.PhotoImage(app_img_deletar)
app_deletar = Button(frame_botoes, command=deletar, image=app_img_deletar, text=" Deletar", width=100, compound=LEFT, relief=GROOVE, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
app_deletar.grid(row=3, column=0, pady=5, padx=10, sticky=NSEW)




l_linha = Label(frame_botoes, relief=GROOVE, text='h', width=1, height=123, anchor=NW, font=('Ivy 1'), bg=co1, fg=co0)
l_linha.place(x=240, y=15)



mostrar_alunos()

janela.mainloop()