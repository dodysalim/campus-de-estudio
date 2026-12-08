# Reparación de Computadoras · PC5 · Redes básicas: IP, máscara y puerta de enlace
#
# EXPLICADO FÁCIL:
# Para que dos equipos hablen en una red necesitan direcciones: una IP, una máscara y
# la puerta de enlace hacia internet.
#
# FÓRMULAS / SINTAXIS:
#   Hosts utilizables = 2^(32 − prefijo) − 2

# Ejemplo local RFC 1918; no se contacta ningún equipo.
# RFC 1918 local example; no device is contacted.
import ipaddress
r = ipaddress.ip_network("192.168.1.0/24")
print("Red:", r, "| máscara:", r.netmask)
print("Equipos utilizables:", r.num_addresses-2)
ip = ipaddress.ip_address("192.168.1.20")
print(ip, "pertenece a la red:", ip in r, "| es privada:", ip.is_private)

# --- RESULTADO ESPERADO ---
# Red: 192.168.1.0/24 | máscara: 255.255.255.0
# Equipos utilizables: 254
# 192.168.1.20 pertenece a la red: True | es privada: True
