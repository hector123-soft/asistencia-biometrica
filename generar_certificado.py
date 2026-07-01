import datetime
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
import os

def generar_certificado():
    cert_file = "cert.pem"
    key_file = "key.pem"

    # Evitar sobrescribir si ya existen
    if os.path.exists(cert_file) and os.path.exists(key_file):
        print("Los certificados SSL ya existen. No es necesario crearlos de nuevo.")
        return

    print("Generando certificado SSL autofirmado...")

    # 1. Generar la clave privada
    clave_privada = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    # 2. Configurar los detalles del certificado (Sujeto y Emisor iguales por ser autofirmado)
    sujeto = emisor = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "PE"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "Lima"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "Lima"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "UTP"),
        x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
    ])

    # 3. Construir el certificado
    certificado = (
        x509.CertificateBuilder()
        .subject_name(sujeto)
        .issuer_name(emisor)
        .public_key(clave_privada.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(datetime.datetime.now(datetime.timezone.utc))
        # Válido por 1 año
        .not_valid_after(datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=365))
        .add_extension(
            x509.SubjectAlternativeName([x509.DNSName("localhost")]),
            critical=False,
        )
        .sign(clave_privada, hashes.SHA256())
    )

    # 4. Guardar la clave privada en key.pem
    with open(key_file, "wb") as f:
        f.write(
            clave_privada.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption()
            )
        )

    # 5. Guardar el certificado en cert.pem
    with open(cert_file, "wb") as f:
        f.write(certificado.public_bytes(serialization.Encoding.PEM))

    print("¡Certificados cert.pem y key.pem generados con éxito!")

if __name__ == "__main__":
    generar_certificado()
