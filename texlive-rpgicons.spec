%global tl_name rpgicons
%global tl_revision 78857

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.9.0
Release:	%{tl_revision}.1
Summary:	Icons for tabletop role-playing games
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/rpgicons
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rpgicons.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rpgicons.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a set of high-quality icons for use in notes for
tabletop role-playing games. The icons are meant to be used in the body
text, but they can also be used in other contexts such as graphics or
diagrams. The package comes in two variants, one based on the l3draw
package, and the other on PGF/TikZ.

