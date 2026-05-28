n1=float(input("digite a primeira nota: "))
n2=float(input("digite a segunda nota: "))
n3=float(input("digite a terceira nota:"))
n4=float(input("digite a quarta nota: "))
media=(n1+n2+n3+n4)/4
print(f"a media do aluno é: {media:.2f}")
if media>= 7.0:
    print("situação: aprovado")
elif media>=4.0:
    print("situação: recuperação")
else:
    print("situção reprovado")
    
