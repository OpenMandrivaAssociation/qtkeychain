%bcond_without qt5
%bcond_without qt6

%define major 1
%define libname %mklibname %{name} %{major}
%define devname %mklibname %{name} -d
%define libqt6name %mklibname Qt6keychain
%define devqt6name %mklibname Qt6keychain -d

Summary:	Platform-independent Qt API for storing passwords securely
Name:		qtkeychain
Version:	0.18.0
Release:	1
License:	LGPLv2+
Group:		Development/KDE and Qt
Url:		https://github.com/frankosterfeld/qtkeychain
Source0:	https://github.com/frankosterfeld/qtkeychain/archive/refs/tags/%{version}.tar.gz
	
# Fix qt6 detection broken by including ECMGeneratePriFile
#Patch0:         qtkeychain-qt6.patch

BuildRequires:	cmake
%if %{with qt5}
BuildRequires:	qmake5
BuildRequires:	cmake(Qt5Core)
BuildRequires:	cmake(Qt5DBus)
BuildRequires:	cmake(Qt5LinguistTools)
BuildRequires:	cmake(Qt5Test)
%endif
BuildRequires:	pkgconfig(libsecret-1)
%if %{with qt6}
BuildRequires:	cmake(Qt6)
BuildRequires:	qmake-qt6
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:	cmake(Qt6DBus)
BuildRequires:	cmake(Qt6Test)
%endif
%description
Platform-independent Qt API for storing passwords securely.


#----------------------------------------------------------------------------
%if %{with qt5}
%package common
Summary:	Common files for %{name} (translations etc)
Group:		System/Libraries

%description common
Common files for %{name} (translations etc).

%files common -f %{name}.lang

#----------------------------------------------------------------------------

%package -n %{libname}
Summary:	Platform-independent Qt API for storing passwords securely
Group:		System/Libraries
Requires:	%{name}-common

%description -n %{libname}
Platform-independent Qt API for storing passwords securely.

%files -n %{libname}
%{_libdir}/libqt5keychain.so.%{major}*
%{_libdir}/libqt5keychain.so.%{version}

#----------------------------------------------------------------------------

%package -n %{devname}
Summary:	Development tools for programs which will use the %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}
Provides:	lib%{name}-devel = %{EVRD}

%description -n %{devname}
This package contains the header files and .so libraries for developing
%{name}.

%files -n %{devname}
%{_includedir}/qt5keychain/
%{_libdir}/libqt5keychain.so
%{_libdir}/cmake/Qt5Keychain
%{_libdir}/qt5/mkspecs/modules/qt_Qt5Keychain.pri
%endif
#----------------------------------------------------------------------------

%if %{with qt6}
%package -n %{libqt6name}
Summary:        %{summary}
Requires:	%{name}-common

%description -n %{libqt6name}
The qt6keychain library allows you to store passwords easily and securely.
 
 
%package -n %{devqt6name}
Summary:        Development files for %{name}-qt6
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6LinguistTools)
Requires:       %{libqt6name} = %{EVRD}
Requires:       cmake(Qt6Core)
# deps referenced in Qt6KeychainLibraryDepends-relwithdebinfo.cmake:  IMPORTED_LINK_INTERFACE_LIBRARIES_RELWITHDEBINFO "Qt6::Core;secret-1;gio-2.0;gobject-2.0;glib-2.0;Qt6::DBus"
# *probably* overlinking and can be pruned, but requires closer inspection
Requires:       pkgconfig(libsecret-1)
 
%description -n %{devqt6name}
This package contains development files for qt6keychain.
%endif

%if %{with qt6}
%files -n %{libqt6name}
%license COPYING
%{_libdir}/libqt6keychain.so.%{major}
%{_libdir}/libqt6keychain.so.%{version}
 
%files -n %{devqt6name}
%{_includedir}/qt6keychain/
%{_libdir}/cmake/Qt6Keychain/
%{_libdir}/libqt6keychain.so
%{_qtdir}/mkspecs/modules/qt_Qt6Keychain.pri
%endif
#---------------------------------------------------------------------------- 

%prep
%autosetup -p1

%build	
%if %{with qt5}
# ECM QtVersionOption caches BUILD_WITH_QT5 as OFF before the project
# option() line, so editing that default still builds Qt 6. The qt5 cmake
# macro appends these arguments to the first configure.
%cmake_qt5 -DBUILD_WITH_QT5:BOOL=ON -DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON
%make_build
test -e bin/libqt5keychain.so.%{version}
cd ..
%endif
	
%if %{with qt6}
export CMAKE_BUILD_DIR=build-qt6
%cmake \
  -DBUILD_WITH_QT6:BOOL=ON
%make_build
cd ..
%endif

%install
%make_install -C build

%make_install -C build-qt6


%find_lang %{name} --with-qt
