print("Sistemas online!")

import glob
import os
import shutil
import subprocess
import webbrowser
from datetime import datetime


tarefas = []


def salvar():
    try:
        with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
            arquivo.write("".join(f"{tarefa}\n" for tarefa in tarefas))
    except OSError as erro:
        print(f"Não foi possível salvar as tarefas: {erro}")


try:
    with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
        tarefas = [linha.strip() for linha in arquivo if linha.strip()]
except FileNotFoundError:
    pass


def abrir(aplicativo):
    local = os.getenv("LOCALAPPDATA", "")
    roaming = os.getenv("APPDATA", "")

    caminhos = {
        "spotify.exe": [os.path.join(roaming, "Spotify", "Spotify.exe")],
        "discord.exe": glob.glob(
            os.path.join(local, "Discord", "app-*", "Discord.exe")
        ),
        "opera.exe": [
            os.path.join(local, "Programs", "Opera", "launcher.exe")
        ],
        "roblox.exe": glob.glob(
            os.path.join(
                local,
                "Roblox",
                "Versions",
                "version-*",
                "RobloxPlayerBeta.exe",
            )
        ),
    }

    caminho = shutil.which(aplicativo)
    if caminho:
        caminhos.setdefault(aplicativo, []).insert(0, caminho)

    for caminho in caminhos.get(aplicativo, []):
        if os.path.isfile(caminho):
            try:
                subprocess.Popen([caminho])
                return True
            except OSError:
                pass

    sites = {
        "spotify.exe": "https://open.spotify.com",
        "discord.exe": "https://discord.com/app",
        "opera.exe": "https://www.opera.com",
        "roblox.exe": "https://www.roblox.com",
    }

    if aplicativo in sites:
        webbrowser.open(sites[aplicativo])
        return True

    return False


agora = datetime.now()
print(f"Data e hora atual: {agora.strftime('%d/%m/%Y %H:%M:%S')}")

while True:
    comando = input("Oque temos para hoje senhor?: ").strip().lower()

    if comando in [
        "oi",
        "olá",
        "bom dia",
        "boa tarde",
        "boa noite",
        "acorda o papai chegou",
    ]:
        print("Olá senhor! Como posso ajudá-lo hoje?")

    elif comando in [
        "horas",
        "hora",
        "que horas são",
        "me diga as horas",
        "me diga a hora",
    ]:
        print(f"Agora são {datetime.now().strftime('%H:%M:%S')} senhor!")

    elif comando in ["data", "que dia é hoje", "me diga a data de hoje"]:
        print(f"A data de hoje é {datetime.now().strftime('%d/%m/%Y')} senhor!")

    elif comando in ["data e hora", "me diga a data e a hora"]:
        print(
            "Data e hora atual: "
            f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} senhor!"
        )

    elif comando == "abrir calculadora":
        print("Abrindo calculadora senhor!")
        abrir("calc.exe")

    elif comando == "abrir bloco de notas":
        print("Abrindo bloco de notas senhor!")
        abrir("notepad.exe")

    elif comando == "abrir spotify":
        print("Abrindo Spotify senhor!")
        abrir("spotify.exe")

    elif comando == "abrir discord":
        print("Abrindo Discord senhor!")
        abrir("discord.exe")

    elif comando == "abrir opera":
        print("Abrindo Opera senhor!")
        abrir("opera.exe")

    elif comando == "abrir roblox":
        print("Abrindo Roblox senhor!")
        abrir("roblox.exe")

    elif comando == "abrir youtube":
        print("Abrindo YouTube senhor!")
        webbrowser.open("https://youtube.com")

    elif comando == "abrir google":
        print("Abrindo Google senhor!")
        webbrowser.open("https://google.com")

    elif comando == "abrir spotify web":
        print("Abrindo Spotify Web senhor!")
        webbrowser.open("https://spotify.com")

    elif comando == "abrir whatsapp":
        print("Abrindo WhatsApp senhor!")
        webbrowser.open("https://whatsapp.com")

    elif comando == "abrir roblox web":
        print("Abrindo Roblox Web senhor!")
        webbrowser.open("https://roblox.com")

    elif comando == "abrir discord web":
        print("Abrindo Discord Web senhor!")
        webbrowser.open("https://discord.com")

    elif comando == "adicionar":
        tarefa = input("Digite a nova tarefa: ").strip()
        if tarefa:
            tarefas.append(tarefa)
            salvar()
            print("Anotado senhor!")
        else:
            print("A tarefa não pode estar vazia senhor.")

    elif comando == "remover":
        if not tarefas:
            print("Não há tarefas para remover senhor.")
            continue

        for numero, tarefa in enumerate(tarefas, 1):
            print(f"{numero}. {tarefa}")

        try:
            escolha = int(
                input("Digite o número da tarefa que deseja remover: ")
            )
        except ValueError:
            print("Digite um número válido senhor.")
            continue

        if 1 <= escolha <= len(tarefas):
            tarefas.pop(escolha - 1)
            salvar()
            print("Tarefa removida senhor!")
        else:
            print("Essa tarefa não está na lista senhor.")

    elif comando == "listar":
        if tarefas:
            print("Aqui estão suas tarefas senhor:")
            for numero, tarefa in enumerate(tarefas, 1):
                print(f"{numero}. {tarefa}")
        else:
            print("Não há tarefas na lista senhor.")

    elif comando in ["tchau", "adeus", "volta a dormir neném"]:
        print("Até mais senhor")
        break

    else:
        print("Desculpe, não entendi o comando senhor")
