# Disenamos un proxy http desde 0

## Problematica

### Necesidad

Durante el desarrollo de ejercicios de pentesting tuve problemas a la hora de ejecutar proxys mas profesionales como BurpSuite y 
OWASP Zap los cuales piden un nivel de recursos de procesamiento con los que no contaba, trabajaba en una laptop con 4 GB de RAM y
un DualCore el cual no me permitia ejecutar BurpSuite y a la vez abrir varias pestanas en el navegador eh ir simultaneando tareas
ademas de que las mismas son herramientas de pago y no contaba con los recursos para pagarlas.

### Objetivo

Disenar un proxy propio que nos capture las conexiones HTTP para nuestros ejercicios de THM o trabajo con fin de ahorrar presupuestos
y garantizar un aprendizaje mas amplio en ciberseguridad, hacking, redes de datos y programacion. Ademas de posibilitar realizar tareas
con equipos de bajos recursos, como laptops o equipos de gama baja.

### Logica de la app

1 - La app sera realizada en python con el fin de facilitar su desarrollo debido a la versatilidad del mismo para el desarrollo de 
herramientas de redes.
2 - Utilizaremos sockets los cuales nos permitiran interactuar con nuestra tarjeta de red.

soc_p = socket.socket(socket(AF_INIT), socket(STREAM))

AF_INIT - para definir que utilizaremos el protocolo IPv4
STREAM - para definir que utilizarenos el protocolo TCP

3 - Establecemos un socket y lo configuramos en modo escucha con nuestra ip de loopback (127.0.0.1) lo que nos permite escuchar todas
las conexiones por el puerto que indicamos

soc_p.bind(127.0.0.1,8080)

	- O podemos solicitar que el usuario defina el puerto en el que se va a abrir el socket
	
	port = int(input("Diga el puerto donde desea establecer el proxy \n"))
	soc_p.bind("127.0.0.1", port)
	
