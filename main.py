import random
import pyqrcode
import png

detalleCompras = [[],[],[],[],[],[]]

def menuOpciones():
  print("¿Qué acción desea realizar?")
  print("* 1) registrar pedido")
  print("* 2) Mostrar pedidos")
  print("* 3) Mostrar detalle de pedido")
  print("* 4) Eliminar pedido")
  print("* 5) Salir del sistema")
  return int(input("Ingrese la opción: "))

def ingresarPedido():
  print("Ingrese los datos del cliente:")
  nombre = input("Nombre: ")
  apellido = input("Apellido: ")
  telefono = input("Teléfono: ")
  direccion = input("Dirección: ")
  detalleCompras[0].append(nombre)
  detalleCompras[1].append(apellido)
  detalleCompras[2].append(telefono)
  detalleCompras[3].append(direccion)
  detalleCompras[4].append(random.randint(1000, 9999))
  print("Seleccione el parquete ofimático a contar")
  print("1) opcion 1: PC + Monitor = $500")
  print("2) opcion 2: PC + Monitor 4K = $2000")
  print("3) opcion 3: Laptop UltraProIA = $1500")
  print("4) opcion 4: Worstation servidor = $3000")
  
  opcion = int(input("Ingrese la opción: "))
  if opcion == 1:
    detalleCompras[5].append(500 + (0.15 * 500))
  elif opcion == 2:
    detalleCompras[5].append(2000 + (0.15 * 2000))
  elif opcion == 3:
    detalleCompras[5].append(1500 + (0.15 * 1500))
  elif opcion == 4:
    detalleCompras[5].append(3000 + (0.15 * 3000))
    
  print("Pedido registrado exitosamente")

def mostrarPedido(i):
  print("Datos del cliente")
  print("* Nombre: ", detalleCompras[0][i])
  print("* Apellido:", detalleCompras[1][i])
  print("* Teléfono: ", detalleCompras[2][i])
  print("* Dirección: ", detalleCompras[3][i])
  print("* Código del pedido: ", detalleCompras[4][i])
  print("* Total a pagar con IVA: ", detalleCompras[5][i])

def mostrarPedidos():
  if len(detalleCompras[0]) == 0:
    print("No hay pedidos registrados")
    return
  else:
    for i in range(len(detalleCompras[0])):
      mostrarPedido(i)
  


def eliminarPedido():
  codigo = print("Ingrese el codigo del pedido: ")
  if codigo in detalleCompras[4]:
    codigoIndex = detalleCompras[4].index(codigo)
    for i in range (len(detalleCompras[0])):
      detalleCompras[i].pop(codigoIndex)
    print("Pedido eliminado con éxito")
  else:
    print("El código ingresado no existe")

def pagoQRPichincha(i):
  textoPago = f"Datos del pago \n * Código del pedido {detalleCompras[4][i]}\n * pago final: $ {detalleCompras[5][i]}\n"

  codigoQr = pyqrcode.create(textoPago)
  nombreArchivo = "CodigoQr.png"
  codigoQr.png(nombreArchivo, scale = 8)
  print("Código QR generado exitosamente")

def mostrarDetallePedido():
  if len(detalleCompras[0]) == 0:
    return
  else:
    codigo = int(input("Ingrese código del pedido: "))
    if codigo in detalleCompras[4]:
      codigoIndex = detalleCompras[4].index(codigo)
      mostrarPedido(codigoIndex)
      pagoQRPichincha(codigoIndex)
    else:
      print("El codigo ingresado no existe")

def main():
  print("Bienvenido a TECHWORD")
  opcion = menuOpciones()
  while opcion != 5:
    if opcion == 1:
      ingresarPedido()
    elif opcion == 2:
      mostrarPedidos()
    elif opcion == 3:
      mostrarDetallePedido()
    elif opcion == 4:
      eliminarPedido()
    opcion = menuOpciones() 
  print("Muchas gracias...")
  
main()
