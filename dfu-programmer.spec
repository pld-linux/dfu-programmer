Summary:	Atmel USB DFU programmer
Summary(pl.UTF-8):	Programator DFU dla układów Atmela z USB
Name:		dfu-programmer
Version:	1.1.0
Release:	1
License:	GPL v2+
Group:		Applications/System
Source0:	https://github.com/dfu-programmer/dfu-programmer/releases/download/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	cd836f7f77f182dc4c4c513565de9527
URL:		https://dfu-programmer.github.io/
BuildRequires:	autoconf >= 2.59
BuildRequires:	automake
BuildRequires:	libusb-devel >= 1.0.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
dfu-programmer is an implementation of the Device Firmware Upgrade
class USB driver that enables firmware upgrades for various USB
enabled (with the correct bootloader) Atmel chips. This program was
created because the Atmel "FLIP" program for flashing devices does not
support flashing via USB on Linux, and because standard DFU loaders do
not work for Atmel's chips.

%description -l pl.UTF-8
dfu-programmer to implementacja sterownika USB klasy Device Firmware
Upgrade (uaktualniania firmware'u urządzeń), pozwalająca na
wykonywanie uaktualnień firmware'ów dla układów Atmela, obsługujących
USB i posiadających właściwy bootloader. Ten program powstał, ponieważ
program "FLIP" Atmela nie obsługuje urządzeń USB pod Linuksem, a
standardowe programy do DFU nie działają poprawnie z układami Atmela.

%prep
%setup -q

%build
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS NEWS README.md
%attr(755,root,root) %{_bindir}/dfu-programmer
%{_mandir}/man1/dfu-programmer.1*
