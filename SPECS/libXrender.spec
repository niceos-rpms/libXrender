%bcond_with     32bit

Name:           libXrender
Version:        0.9.12
Release:        1%{?dist}
Summary:        Library for the X11 Render extension
Summary(ru):    Библиотека для расширения X11 Render
License:        MIT
URL:            http://www.x.org/
Source0:        http://ftp.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libX11-devel

Requires:       libX11

Provides:       pkgconfig(xrender)

%description
libXrender provides an Xlib-compatible interface to the X Render extension.
It is used to support alpha blending, anti-aliased primitives, and other
rendering operations via the X server.

%description -l ru
libXrender предоставляет Xlib-совместимый интерфейс к расширению X Render.
Библиотека используется для поддержки альфа-смешивания, сглаженных примитивов и
других операций рендеринга через X-сервер.

%package devel
Summary:        Development files for libXrender library
Summary(ru):    Файлы для разработки приложений с использованием libXrender
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files and development libraries
required to build applications that use libXrender.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и библиотеки разработки,
необходимые для сборки приложений, использующих libXrender.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install 
%endif

find %{buildroot} -name '*.la' -delete

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_includedir}/*
%{_libdir}/pkgconfig
%{_libdir}/*.so
%{_datadir}/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 0.9.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
