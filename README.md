<img width="1025" height="460" alt="diagrama de proceso2" src="https://github.com/user-attachments/assets/702e6e31-3b60-4f1f-b7be-f8bdaa8925f2" /><img width="2160" height="1878" alt="Diagrama de clases UML" src="https://github.com/user-attachments/assets/68a51928-2a83-4a51-ae0d-6a54425d6d19" />
<img width="623" height="450" alt="diagramas" src="https://github.com/user-attachments/assets/397f4f06-f2dc-450f-a407-e39d850c86db" />
<img width="1254" height="369" alt="diagrama de proceso 1" src="https://github.com/user-attachments/assets/293eaa73-81ba-4bce-a879-5c2c3669d5b3" />



# software-agencia-de-viajes-
creación de un software   y informe con los datos requeridos 
informe :
#2.Descripción de la empresa
Viajes Aventura es una agencia de viajes dedicada a ofrecer destinos y paquetes turísticos a sus clientes.
Para mejorar la administración de sus servicios, se propone desarrollar un sistema informático que permita gestionar destinos, paquetes turísticos, usuarios y reservas de manera organizada y segura.


#3.Requisitos Funcionales
RF-01: Registro de Usuarios
El sistema deberá permitir que los clientes creen una cuenta ingresando nombre, correo electrónico y contraseña. 
RF-02: Inicio de Sesión
El sistema deberá permitir que los usuarios registrados inicien sesión mediante correo electrónico y contraseña. 
RF-03: Validación de Credenciales
El sistema deberá validar que las credenciales ingresadas correspondan a un usuario registrado antes de otorgar acceso al sistema. 
RF-04: Registrar Destino Turístico
El sistema deberá permitir al administrador registrar nuevos destinos turísticos indicando nombre, ubicación, descripción y costo asociado.  
RF-05: Modificar Destino Turístico
El sistema deberá permitir al administrador actualizar la información de un destino turístico registrado. 
RF-06: Eliminar Destino Turístico
El sistema deberá permitir al administrador eliminar destinos turísticos existentes. 
RF-07: Consultar Destinos Turísticos
El sistema deberá permitir a los usuarios visualizar la lista de destinos turísticos disponibles. 
RF-08: Crear Paquetes Turísticos
El sistema deberá permitir al administrador crear paquetes turísticos asociados a uno o más destinos. 
RF-09: Registrar Fechas de Viaje
El sistema deberá permitir definir fechas de salida y retorno para cada paquete turístico. 
RF-10: Registrar Costos de Paquetes
El sistema deberá permitir registrar y actualizar el costo de cada paquete turístico. 
RF-11: Consultar Paquetes Disponibles
El sistema deberá permitir a los usuarios consultar los paquetes turísticos disponibles. 
RF-12: Calcular Costos de Viaje
El sistema deberá calcular automáticamente el costo total de un paquete turístico considerando los destinos asociados
RF-13: Realizar Reserva
El sistema deberá permitir a los clientes realizar reservas de paquetes turísticos disponibles. 
RF-14: Registrar Reserva
El sistema deberá almacenar la información de cada reserva realizada por los usuarios. 
RF-15: Consultar Historial de Reservas
El sistema deberá permitir a los clientes visualizar el historial de reservas efectuadas. 
RF-16: Modificar Reserva
El sistema deberá permitir actualizar información de una reserva existente cuando corresponda. 
RF-17: Cancelar Reserva
El sistema deberá permitir cancelar una reserva previamente registrada
RF-18: Validar Información Ingresada
El sistema deberá validar los datos ingresados por los usuarios antes de almacenarlos en la base de datos. 
RF-19: Almacenar Información en Base de Datos
El sistema deberá guardar la información de usuarios, destinos, paquetes turísticos y reservas en una base de datos persistente
RF-20: Gestión de Seguridad
El sistema deberá proteger el acceso a la información mediante mecanismos de autenticación y control de acceso de usuarios. 




#4.Requisitos No Funcionales
RNF-01: Usabilidad
El sistema deberá proporcionar una interfaz intuitiva y fácil de utilizar para clientes y administradores, permitiendo realizar las tareas principales sin capacitación especializada. 
RNF-02: Disponibilidad
El sistema deberá estar disponible para su utilización durante el horario de operación definido por la empresa. 
RNF-03: Rendimiento
El sistema deberá responder a las consultas y operaciones realizadas por los usuarios en un tiempo inferior a 3 segundos bajo condiciones normales de uso. 
RNF-04: Seguridad de Acceso
El sistema deberá requerir autenticación mediante usuario y contraseña antes de permitir el acceso a las funcionalidades protegidas. 
RNF-05: Protección de Contraseñas
Las contraseñas de los usuarios deberán almacenarse cifradas o mediante funciones hash para evitar su exposición en caso de acceso no autorizado a la base de datos
RNF-06: Integridad de Datos
El sistema deberá garantizar que los datos almacenados sean consistentes y válidos mediante mecanismos de validación y control de errores. 
RNF-07: Persistencia de Datos
La información de usuarios, destinos, paquetes turísticos y reservas deberá mantenerse almacenada permanentemente en una base de datos. 
RNF-08: Mantenibilidad
El código fuente deberá desarrollarse utilizando Programación Orientada a Objetos para facilitar futuras actualizaciones y correcciones. 
RNF-09: Escalabilidad
La estructura del sistema deberá permitir la incorporación de nuevas funcionalidades sin afectar significativamente las existentes. 
RNF-10: Confiabilidad
El sistema deberá operar de forma estable y minimizar errores durante su ejecución dentro del entorno compatible definido ,procesando correctamente  las entradas validas de los  usuarios y manejando de manera controlada la excepciones o fallos 
RNF-11: Validación de Información
El sistema deberá validar los datos ingresados por los usuarios antes de procesarlos o almacenarlos. 
RNF-12: Compatibilidad
El sistema deberá poder ejecutarse correctamente en equipos que cuenten con Python y SQLite instalados. 
RNF-13: Legibilidad del Código
El código fuente deberá estar documentado y organizado en módulos para facilitar su comprensión y mantenimiento instalado indicando si aplica la versión  mínima o sistema operativo especifico . Verificando  la disponibilidad del entorno  y la base de datos antes de operar para evitar fallos no controlados. 
RNF-14: Respaldo de Información
La base de datos deberá permitir la realización de copias de seguridad para evitar la pérdida de información. 
RNF-15: Manejo de Errores
El sistema deberá mostrar mensajes claros al usuario cuando ocurra un error de validación o procesamiento.

#

ID	|| Requerimiento funcional	|| Prioridad 	  ||  Justificación

RF-01|| Registro de Usuarios    ||     alta     ||	Permite crear cuentas para acceder al sistema.

RF-02|| Inicio de Sesión        ||     alta	     ||   Es necesario para controlar el acceso de los usuarios.

RF-03 || Validación de Credenciales|| alta	||Garantiza que solo usuarios autorizados ingresen al sistema

RF-04||Registrar Destino Turístico|||alta||	Es una función fundamental para gestionar la oferta de viajes.

RF-05||	Modificar Destino Turístico||media	||Permite mantener actualizada la información de los destinos.

RF-06||Eliminar Destino Turístico||Media||Facilita la administración de destinos obsoletos o no disponible


RF-07||Consultar Destinos Turísticos||	Alta ||Los clientes necesitan visualizar los destinos disponibles.

RF-08	||Crear Paquetes Turísticos  ||Alta ||	Es esencial para ofrecer servicios turísticos a los clientes.

RF-09	||Registrar Fechas de Viaje ||alta	Permite definir la planificación de cada paquete turístico.

RF-10	||Registrar Costos de Paquetes||Alta||Necesario para informar y gestionar los precios de venta.

RF-11	||Consultar Paquetes Disponibles ||Alta ||	Permite a los clientes conocer las opciones disponibles.
RF-12||	Calcular Costos de Viaje ||	Media ||	Automatiza el cálculo de precios y reduce errores.

	
RF-13||	Realizar Reserva||alta	||Constituye el objetivo principal del sistema.

RF-14	||Registrar Reserva || alta	||Permite almacenar la información de cada reserva realizada

RF-15||	Consultar Historial de Reservas ||media	||  Facilita el seguimiento de reservas efectuadas por los clientes.
	
RF-16	||Modificar Reserva||	media||	Permite actualizar datos cuando sea necesario.

RF-17	||Cancelar Reserva||	alta||	Entrega flexibilidad en la gestión de reservas.

RF-18	||Validar Información Ingresada|| Alta||	Evita errores e inconsistencias en los datos almacenados.

RF-19	||Almacenar Información en Base de Datos||Alta||	Garantiza la persistencia de la información del sistema.

RF-20	||Gestión de Seguridad|| Alta||	Protege los datos y el acceso al sistema.




5.2. Priorización de requisitos no funcionales.
ID	||Requerimiento no funcional  ||	Prioridad	|| Justificación
RNF-01	||Usabilidad ||	Alta ||	Facilita que clientes y administradores utilicen el sistema de manera sencilla y eficiente.
RNF-02 ||	Disponibilidad ||	Alta ||	Permite que el sistema esté operativo durante el horario de atención de la agencia.
RNF-03||	Rendimiento||	Media ||	Permite realizar consultas y operaciones rápidamente, mejorando la experiencia del usuario.
RNF-04	||Seguridad de Acceso	|| Alta||	Evita que personas no autorizadas accedan a las funcionalidades protegidas del sistema.
RNF-05	||Protección de Contraseñas	|| Alta	 ||Protege las credenciales de los usuarios y reduce el riesgo de exposición de información sensible.
RNF-06||	Integridad de Datos	||Alta||	Garantiza que la información almacenada sea correcta, válida y consistente.
RNF-07||	Persistencia de Datos	||Alta||	Permite conservar la información de usuarios, destinos, paquetes turísticos y reservas.
RNF-08||	Mantenibilidad	||Media||	Facilita realizar modificaciones, actualizaciones y correcciones en el código del sistema.
RNF-09||	Escalabilidad||	Media	||Permite incorporar nuevas funcionalidades sin afectar significativamente el funcionamiento del sistema.
RNF-10||	Confiabilidad	||Alta	Permite que el sistema funcione correctamente y disminuye los errores durante su utilización.
RNF-11	||Validación de Información||	Alta||	Evita el ingreso de datos incorrectos que puedan afectar el funcionamiento del sistema.
RNF-12	||Compatibilidad	||Alta||	Garantiza que el sistema pueda ejecutarse en equipos que cuenten con Python y SQLite.
RNF-13	||Legibilidad del Código||	Media	||Facilita la comprensión, mantenimiento y futuras modificaciones del código fuente.
RNF-14||	Respaldo de Información	||Alta	||Permite realizar copias de seguridad para prevenir la pérdida de información importante.
RNF-15||	Manejo de Errores	||Alta||	Permite informar claramente los errores y facilita que los usuarios puedan corregirlo





