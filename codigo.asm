SECTION .data
    fmt_str db '%s', 0
    fmt_int db '%d', 0
    newline db 10, 0
    msg_1 db '123', 0
    msg_2 dd 456

SECTION .text
    extern printf
    global _start

_start:

    push msg_1
    push fmt_str
    call printf
    add esp, 8

    push dword [msg_2]
    push fmt_int
    call printf
    add esp, 8
    push newline
    call printf
    add esp, 4

    mov ebx, 0
    mov eax, 1
    int 80h