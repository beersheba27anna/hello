from unittest_print import print_results, print_test
from functions import is_ipv4, is_ip_octet, is_mobile_israel
octets_valid = ['0','100','255','99','111','199','249','200']
octets_invalid =['00','01','000','256', '300','-20',' 10', '1 9', '1.','0111','1110']
ip_addresses_valid=['0.0.0.0','1.10.125.200','255.255.255.0', '100.199.0.0']
ip_addresses_invalid=['0.0.0','1,10.125.200','255.255.255.256', '100.199.0.*','1.100 .200.0','(1.1.2.3)']
israel_mobile_valid = ['+972-55-1234567',
    '059-7334455',
    '+972-551234567',
    '+972-551234567',
    '0597334455',
    ]
israel_mobile_invalid = ['972-55-1234567',
    '059--7334455',
    '+972-5 51234567',
    '+972-5512345678',
    '059733445',
    '551234567',
    '+972--55-1234567',
    '0601234567'
    ]
for octet in octets_valid:
    print_test(f"check IP octet {octet}", True, is_ip_octet(octet))
for octet in octets_invalid:
    print_test(f"check IP octet {octet}", False, is_ip_octet(octet))  
for address in ip_addresses_valid:
    print_test(f"check IPv4 address {address}", True, is_ipv4(address)) 
for address in ip_addresses_invalid:
    print_test(f"check IPv4 address {address}", False, is_ipv4(address)) 
for phone_number in israel_mobile_valid:
    print_test(f"check Israel mobile phone number {phone_number}", True,\
                is_mobile_israel(phone_number)) 
for phone_number in israel_mobile_invalid:
    print_test(f"check Israel mobile phone number {phone_number}", False,\
                is_mobile_israel(phone_number))                 
print_results()
