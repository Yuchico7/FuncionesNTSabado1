def crear_lista_estudiantes(numeroEstudiantes):
    estudiantes=[]
    for i in range(numeroEstudiantes):
        estudiante={}
        estudiante["id"]=input("Digita tu id: ")
        estudiante["nombres"]=input("Digita tus nombres: ")
        estudiante["documento"]=input("Digita tu documento: ")
        estudiante["semestre"]=input("Digita tu semestre: ")
        estudiante.append(estudiante)
    return estudiantes
crear_lista_estudiantes(5)