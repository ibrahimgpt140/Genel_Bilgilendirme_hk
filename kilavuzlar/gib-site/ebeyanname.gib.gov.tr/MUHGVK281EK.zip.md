---
tur: "İVD duyuru sayfası kılavuzu"
baslik: "Muhtasar ve prim hizmet beyannamesi GVK 281 eki şube bazında ödemeler formatı (XSD)"
kaynak: "https://ebeyanname.gib.gov.tr/MUHGVK281EK.zip"
gib_sayfa: "https://intvrg.gib.gov.tr/intvrg_duyuru/duyurular.html"
sha256: 9432dbe5c62e59c888235e98f46d2b6b3ea0696b618e9d9f77dfd843ab601005
boyut_bayt: 1449
donusturme: "zip içeriği"
alindi: 2026-12-16
---

# Muhtasar ve prim hizmet beyannamesi GVK 281 eki şube bazında ödemeler formatı (XSD)

## MUHGVK281EK/muhgvk281ek.xsd

<?xml version="1.0" encoding="UTF-8"?>
<!-- edited with XMLSpy v2009 sp1 (http://www.altova.com) by mmmm (EMBRACE) -->
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" elementFormDefault="qualified" attributeFormDefault="unqualified">
	<xs:element name="vimveritransferi" type="muhgvk281Bildirimi_type"/>
	<xs:complexType name="protokol_ozelType">
		<xs:sequence>
			<xs:element name="bilgidonem" type="bilgiDonem_type">
				<xs:annotation>
					<xs:documentation>Bilginin Ait Olduğu Dönem (YYYYAA-YYYYAA)</xs:documentation>
				</xs:annotation>
			</xs:element>
			<xs:element name="dosyano" type="dosyaNo_type">
				<xs:annotation>
					<xs:documentation>Birden Fazla Dosya Gönderilmesi Gerektiğinde </xs:documentation>
				</xs:annotation>
			</xs:element>
		</xs:sequence>
	</xs:complexType>
	<xs:complexType name="protokol_geneltype">
		<xs:annotation>
			<xs:documentation>Şema Bilgileri</xs:documentation>
		</xs:annotation>
		<xs:sequence>
			<xs:element name="vkn" type="vergiNo_type">
				<xs:annotation>
					<xs:documentation>Bilgi Gönderen Kuruluşun Vergi Kimlik Numarası</xs:documentation>
				</xs:annotation>
			</xs:element>
			<xs:element name="vdKodu" type="vdKodu_type"/>
			<xs:element name="thkFisNo" type="thkFisNo_type"/>
			<xs:element name="unvan" type="unvan_type">
				<xs:annotation>
					<xs:documentation>Bilgi Gönderen Kuruluşun Unvanı</xs:documentation>
				</xs:annotation>
			</xs:element>
		</xs:sequence>
		<xs:attribute name="kuruluskodu" use="required">
			<xs:annotation>
				<xs:documentation>Bilgi Gönderen Kuruluşun Kodu</xs:documentation>
			</xs:annotation>
			<xs:simpleType>
				<xs:restriction base="xs:NMTOKEN">
					<xs:enumeration value="110"/>
				</xs:restriction>
			</xs:simpleType>
		</xs:attribute>
	</xs:complexType>
	<xs:complexType name="muhgvk281Bildirimi_type">
		<xs:sequence>
			<xs:element name="protokol">
				<xs:complexType>
					<xs:sequence>
						<xs:element name="genel" type="protokol_geneltype"/>
						<xs:element name="ozel" type="protokol_ozelType"/>
					</xs:sequence>
				</xs:complexType>
			</xs:element>
			<xs:element name="ozelBilgiler" type="ozelBilgiler_type" maxOccurs="unbounded"/>
		</xs:sequence>
	</xs:complexType>
	<xs:complexType name="ozelBilgiler_type">
		<xs:sequence>
			<xs:element name="subeKod" type="integer6_type"/>
			<xs:element name="odemeBildirimleri" type="odemeBildirimleri_type" minOccurs="0"/>
		</xs:sequence>
	</xs:complexType>
	<xs:complexType name="odemeBildirimleri_type">
		<xs:sequence>
			<xs:element name="odemeBildirimi" type="odemeBildirimi_type" maxOccurs="unbounded"/>
		</xs:sequence>
	</xs:complexType>
	<xs:complexType name="odemeBildirimi_type">
		<xs:sequence>
			<xs:element name="soyadi" type="soyad_type"/>
			<xs:element name="adi" type="ad_type" minOccurs="0"/>
			<xs:element name="adres" type="adres_type"/>
			<xs:element name="tcKimlikNo" type="tcKimlikNo_type" minOccurs="0"/>
			<xs:element name="vkno" type="vergiNo_type" minOccurs="0"/>
			<xs:element name="turKodu" type="turKodu_type"/>
			<xs:element name="gayrisafiTutar" type="tutar_type"/>
			<xs:element name="odemeTur" type="turKodu_type"/>
			<xs:element name="odemeTarih" type="tarih_type" minOccurs="0"/>
			<xs:element name="odemeSeriSiraNo" type="nonEmptyString_type" minOccurs="0"/>
			<xs:element name="kesintiTutari" type="tutar_type"/>
			<xs:element name="kdvTevkifati" type="turKodu_type" minOccurs="0"/>
			<xs:element name="adresNo" type="adresNumarasi_type" minOccurs="0"/>
		</xs:sequence>
	</xs:complexType>
	<xs:simpleType name="unvan_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="2"/>
			<xs:maxLength value="52"/>
			<xs:whiteSpace value="collapse"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="bilgiDonem_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="13"/>
			<xs:maxLength value="13"/>
			<xs:pattern value="\d\d\d\d\d\d[\-]\d\d\d\d\d\d"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="dosyaNo_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="1"/>
			<xs:maxLength value="3"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="vdKodu_type">
		<xs:restriction base="xs:string">
			<xs:length value="6"/>
			<xs:pattern value="\d+"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="integer6_type">
		<xs:restriction base="xs:nonNegativeInteger">
			<xs:maxInclusive value="999999"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="soyad_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="2"/>
			<xs:maxLength value="30"/>
			<xs:whiteSpace value="collapse"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="ad_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="1"/>
			<xs:maxLength value="30"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="adres_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="1"/>
			<xs:maxLength value="120"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="tcKimlikNo_type">
		<xs:restriction base="xs:string">
			<xs:length value="11"/>
			<xs:pattern value="\d+"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="turKodu_type">
		<xs:restriction base="nonEmptyString_type"/>
	</xs:simpleType>
	<xs:simpleType name="nonEmptyString_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="1"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="tutar_type">
		<xs:restriction base="xs:decimal">
			<xs:fractionDigits value="2"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="tarih_type">
		<xs:restriction base="xs:string">
			<xs:length value="8"/>
			<xs:pattern value="\d+"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="adresNumarasi_type">
		<xs:restriction base="xs:string">
			<xs:length value="10"/>
			<xs:pattern value="\d+"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="thkFisNo_type">
		<xs:restriction base="xs:string">
			<xs:minLength value="20"/>
			<xs:maxLength value="20"/>
		</xs:restriction>
	</xs:simpleType>
	<xs:simpleType name="vergiNo_type">
		<xs:restriction base="xs:string">
			<xs:length value="10"/>
			<xs:pattern value="\d+"/>
		</xs:restriction>
	</xs:simpleType>
</xs:schema>
