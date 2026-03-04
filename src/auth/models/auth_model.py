"""Entidades de dominio para o modulo auth."""

from enum import Enum


class AuthProvider(str, Enum):
    """Provedores de autenticacao suportados."""

    LOCAL = "local"
    GMAIL = "gmail"
    YAHOO = "yahoo"
    MICROSOFT = "microsoft"
    KEYCLOAK = "keycloak"
    LDAP = "ldap"


class AuthMode(str, Enum):
    """Modos de autenticacao suportados por provedor."""

    LOCAL = "local"
    OAUTH2 = "oauth2"
    OPENID_CONNECT = "openid_connect"
    LDAP = "ldap"
