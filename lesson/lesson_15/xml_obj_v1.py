import xmltodict
# pip install xmltodict


with open('xml_format.xml') as file:
    root_xml = xmltodict.parse(file.read())
print(root_xml)
print(type(root_xml))
group_dict = root_xml.get('groups').get('group')
if group_dict.get('timingExbytes').get('bbo') is not None:
    print(f"Group: {group_dict.get('name')}, bbo: {group_dict.get('timingExbytes').get('bbo')}")
else:
    print(f"Group: {group_dict.get('name')}, bbo: Не знайдено")


group_dict['newValue'] = "NewValue"
group_dict['name'] = 'IVAN'
print(root_xml)
with open('xml_format2.xml', 'w') as file:
    file.write(xmltodict.unparse(root_xml, pretty=True))