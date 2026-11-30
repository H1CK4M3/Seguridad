import socket

ip = "127.0.0.1"
port = ""
enlace = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

## Logica principal del proxy_app

def logic_proxy():
	crear_socket()
	print ("Traffic HTTP:\n")
	control_http()
	enlace.close()
	
## Creacion del socket para reciver los paquetes
def crear_socket():
	port = int(input("\n Defina el puerto de escucha:"))

	## Definiendo la conexion y estableciendolo en escucha
	
	enlace.bind ((ip, port))
	enlace.listen(10)

## Creando la captura del trafico y el reenvio del mismo

def control_http():	
	while True:
		enlace_client, ip_client = enlace.accept()
		connet = enlace_client.recv(4096)
		solicitud = connet.decode("utf-8", errors = "ignore")
		print (solicitud)
		text_div = solicitud.split("\n")

		for text_div in text_div:
			if text_div.startswith("Host:"):
				ip_dst = text_div.replace("Host: ", "").strip()
				print (ip_dst)
				break

		ip_div = ip_dst.split(":")
		ip_envio = ip_div[0]

		if len(ip_div) > 1:
			puerto_reenvio = int(ip_div[1])
		else:
			puerto_reenvio = 80
		
		try:
			reenvio_soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
			reenvio_soc.connect((ip_envio, puerto_reenvio))
			reenvio_soc.send(connet)

			while True:
					respuesta = reenvio_soc.recv(4096)
					if not respuesta:
						break
					enlace_client.send(respuesta)
					text_respt = respuesta.decode("utf-8", errors = "ignore")
					print (text_respt)
		
					reenvio_soc.close()
		except Exception as e:
				print (f"[-] Error al establecer conexion con {ip_envio}: {e}")

		soc_https = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		https_text = soc_https.decode("utf-8", errors = "ignore")
		https_rqs_div = https_text.split("\n") 

		for https_rqs_div in https_rqs_div:
			if https_rqs_div.startswith("CONNECT: "):
				dom_dst = https_rqs_div.replace("CONNECT: ","").strip()
				print ("La IP en HTTPS es:",dom_dst)
				break

		enlace_client.close()
		reenvio_soc.close()

logic_proxy()

