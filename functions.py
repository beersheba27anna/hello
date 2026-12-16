import re


def ip_octet_pattern()->str:
    """
    returns pattern-regex for checking match of IPv4 octet
    number from 0 to 255
    """
    return ''


def is_ip_octet(ip_octet:str)->bool:
    return re.fullmatch(ip_octet_pattern(), ip_octet) is not None


def ipv4_pattern() -> str:
    """
    returns pattern-regex for checking match of IPv4 address
    four IP octets separated by dot
    0.0.0.0
    1.10.125.200
    255.255.255.0
    100.199.0.0
    """
    return ''


def is_ipv4(ip_address:str)->bool:
    return re.fullmatch(ipv4_pattern(),ip_address) is not None


def mobile_israel_pattern() ->str:
    """
    returns pattern-regex for checking match of Israel mobile phone number
    Israel international code +972- (may or may not exist) 
    Operator code: if there is international code from '50' to '59' inclusive 
    if there is no international code from '050' to '059'
    After operator code there may or may not exists dash
    7 any digits
    examples valid Israel phone numbers
    +972-55-1234567
    059-7334455
    +972-551234567
    +972-551234567
    0597334455

    """
    return ''


def is_mobile_israel(phone_number: str)->bool:
    return re.fullmatch(mobile_israel_pattern(),phone_number) is not None