# SQLi Blind  

## Basada en Tiempo

### Identificacion

1 - Para identificar la posibilidad de existencia de dicha vulnerabilidad miramos las urls mientras las visitamos y si en alguna existe 
    un algun parametro seguido de ? pudieramos verificar si no se sanea la peticion antes de enviarla probar la explotacion de dicha 
    vulnerabilidad o cualquier otra parametro que traiga ? detras es una oferta a probar.

2 - Identificar los formularios dentro del sitio con fin de ver y analizar todas las interacciones con las bases de datos del propio
    sistema.

3 - 
### Explotacion

La explotacion de esta vulnerabilidad depende del servidor de base de datos en cuestion

- SQL Server

'if (1=1) waitfor delay '00:00:XX' - Para afirmacion verdadera
'if (1=2) waitfor delay '00:00:XX' - Para afirmacion falsa


## Basada en Contenido


## Notas Importantes

- Existen caracteres en las url los cuales son necesarios de conocer para entender mejor como funcionan las mismas muchos de ellos 
son caracteres especiales y otros son encodeados debido a que por la web no se pueden enviar de esta forma como los espacios y las
comillas

	1 - ? - Es un caracter divisor y extremadamente importante el mismo nos indica hasta donde llega la url de hay en adelante
		son parametros los cuales pueden ser atributos de variables o consultas de tipo sql.
	2 - % - Indica que los 2 valores que van luego de este son valores en hexadecimal y no los tome en la consulta
		Valores importantes en exadecimal
		%20 - espacio
		%27 - comilla simple
		%3D - igual
		%22 - comilla doble

