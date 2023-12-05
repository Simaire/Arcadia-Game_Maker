import shutil
import os
import lib.tools as tools
import lib.RSA as RSA

rootpath = os.path.dirname(__file__)

if os.path.exists(rootpath+'/input/File') == True:
    print("Dosier File detecter: /input/File")
    filepath = rootpath+'/input/File'
else:
    filepath = input("Chemin du dossier file: ")

shutil.make_archive(rootpath+"/output/File","tar",root_dir=filepath)
gamefile = list(tools.binary.read(rootpath+"/output/File.tar"))

if os.path.exists(rootpath+'/input/lunch.py') == True:
    print("Fichier lunch detecter: /input/lunch.py")
    filepath = rootpath+'/input/lunch.py'
else:
    filepath = input("Chemin du fichier lunch: ")

gamelunch = list(tools.binary.read(filepath))

if os.path.exists(rootpath+'/input/info.json') == True:
    print("Fichier info detecter: /input/info.json")
    filepath = rootpath+'/input/info.json'
else:
    filepath = input("Chemin du fichier lunch: ")

info = list(tools.binary.read(filepath))


with open(rootpath+'/sample/index.py', 'r') as file:
    content = file.read()

content = content.replace('gamelunch = "sample"', 'gamelunch = '+str(gamelunch))
content = content.replace('gamefile =  "sample"', 'gamefile = '+str(gamefile))
content = content.replace('info = "sample"', 'info = '+str(info))

with open(rootpath+'/output/index.py', 'w') as file:
    file.write(content)

RSA.chiffre(tools.binary.read(rootpath+'/output/index.py'),rootpath+"/output/"+input("Nom du jeux: ")+".agf",rootpath+"/public.pem")