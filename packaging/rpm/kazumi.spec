%global debug_package %{nil}
Name:           kazumi
Version:        2.4.5
Release:        1%{?dist}
Summary:        Cross-platform anime streaming application

License:        GPL-3.0-only
URL:            https://github.com/Predidit/Kazumi

Source0:        Kazumi_linux_%{version}_amd64.tar.gz
Source1:        io.github.Predidit.Kazumi.desktop
Source2:        logo_linux.png
Source3:        LICENSE

BuildArch:      x86_64
BuildRequires:  desktop-file-utils
BuildRequires:  patchelf

%description
Kazumi is a cross-platform anime streaming
application based on Flutter.

It supports customizable content collection
rules, online playback, danmaku comments,
and real-time video upscaling.

This RPM repackages the official upstream
Linux binary distribution for Fedora.

%prep
%setup -q -c

%build
# Official upstream precompiled binary.

%install
# Install the complete Flutter application bundle.
mkdir -p %{buildroot}/opt/Kazumi
cp -a . %{buildroot}/opt/Kazumi/

# Remove invalid upstream build paths from ELF RUNPATH.
# Preserve valid $ORIGIN paths.

find %{buildroot}/opt/Kazumi/lib -type f -name '*.so' \
  -exec sh -c '
    for f do
      rpath=$(patchelf --print-rpath "$f")

      case "$rpath" in
        *"/home/runner/work/Kazumi/"*)
          patchelf --remove-rpath "$f"
          ;;
      esac
    done
  ' sh {} +

# Create executable link.
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Kazumi/kazumi \
  %{buildroot}%{_bindir}/kazumi

# Install desktop entry.
mkdir -p %{buildroot}%{_datadir}/applications
install -m 0644 %{SOURCE1} \
  %{buildroot}%{_datadir}/applications/io.github.Predidit.Kazumi.desktop

# Install application icon.
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/512x512/apps
install -m 0644 %{SOURCE2} \
  %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/io.github.Predidit.Kazumi.png

# Install license.
mkdir -p %{buildroot}%{_licensedir}/%{name}
install -m 0644 %{SOURCE3} \
  %{buildroot}%{_licensedir}/%{name}/LICENSE

# Validate desktop entry.
desktop-file-validate \
  %{buildroot}%{_datadir}/applications/io.github.Predidit.Kazumi.desktop

%files
%dir /opt/Kazumi
/opt/Kazumi/*
%{_bindir}/kazumi
%{_datadir}/applications/io.github.Predidit.Kazumi.desktop
%{_datadir}/icons/hicolor/512x512/apps/io.github.Predidit.Kazumi.png
%license %{_licensedir}/%{name}/LICENSE

%changelog
* Sat Nov 21 2026 PR1TEA - 2.4.5-1
- Initial RPM binary repackaging for Fedora.
- Add desktop integration and application icon.
- Include upstream GPLv3 license text.
- Remove invalid upstream Flutter plugin RUNPATH entries.
