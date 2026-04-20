class NodoAST:
    def traducirAsm(self): raise NotImplementedError()

class NodoFuncion(NodoAST):
    def __init__(self, tipo, nombre, parametros, cuerpo):
        self.tipo = tipo
        self.nombre = nombre
        self.parametros = parametros
        self.cuerpo = cuerpo

    def traducirAsm(self):
        seccion_data = "SECTION .data\n    fmt_str db '%s', 0\n    fmt_int db '%d', 0\n    newline db 10, 0\n"
        seccion_text = "\nSECTION .text\n    extern printf\n    global _start\n\n_start:\n"
        cuerpo_asm = ""
        datos_asm = ""
        for inst in self.cuerpo:
            if isinstance(inst, NodoPrint):
                codigo, dato = inst.traducirAsm()
                cuerpo_asm += codigo
                datos_asm += dato
        footer = "\n    mov ebx, 0\n    mov eax, 1\n    int 80h\n"
        return seccion_data + datos_asm + seccion_text + cuerpo_asm + footer

class NodoPrint(NodoAST):
    _contador = 0
    def __init__(self, contenido, nueva_linea):
        self.contenido = contenido
        self.nueva_linea = nueva_linea

    def traducirAsm(self):
        NodoPrint._contador += 1
        label = f"msg_{NodoPrint._contador}"
        valor = self.contenido.valor[1] if hasattr(self.contenido, 'valor') else "0"
        es_numero = self.contenido.valor[0] == 'NUMBER'
        formato = "fmt_int" if es_numero else "fmt_str"
        dato = f"    {label} db '{valor}', 0\n" if not es_numero else f"    {label} dd {valor}\n"
        asm = f"\n    push {'dword [' + label + ']' if es_numero else label}\n"
        asm += f"    push {formato}\n"
        asm += "    call printf\n"
        asm += "    add esp, 8\n"
        if self.nueva_linea:
            asm += "    push newline\n"
            asm += "    call printf\n"
            asm += "    add esp, 4\n"
        return asm, dato

class NodoNumero(NodoAST):
    def __init__(self, valor):
        self.valor = valor

class NodoIdentificador(NodoAST):
    def __init__(self, nombre):
        self.nombre = nombre