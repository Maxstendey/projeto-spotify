import streamlit as st
 
musicas = {
    "System Of A Down":{
        "Violent Pornography":"https://www.youtube.com/watch?v=WWXcpWliHSY&list=RDWWXcpWliHSY&start_radio=1",
        "Radio/Video":"https://www.youtube.com/watch?v=DmmYAX8Phig&list=RDDmmYAX8Phig&start_radio=1",
        "Lonely Day":"https://www.youtube.com/watch?v=tc5Blan1f8o&list=RDtc5Blan1f8o&start_radio=1"
    },
    "Deftones":{
        "My Own Summer":"https://www.youtube.com/watch?v=VAHqzS5PcaU&list=RDVAHqzS5PcaU&start_radio=1",
        "Change":"https://www.youtube.com/watch?v=oSDNIINcK08&list=RDoSDNIINcK08&start_radio=1",
        "Sextape":"https://www.youtube.com/watch?v=b92EKemUA4A&list=RDb92EKemUA4A&start_radio=1"
    },
    "Trash Poll":{
        "Ai Droga":"https://www.youtube.com/watch?v=aQTNDKXsJ4E&list=RDaQTNDKXsJ4E&start_radio=1",
        "GAROTA ALTERNATIVA":"https://www.youtube.com/watch?v=UY8ctpPyLcE&list=RDUY8ctpPyLcE&start_radio=1",
        "MAYDAY":"https://www.youtube.com/watch?v=OIMPsFUqFr8&list=RDOIMPsFUqFr8&start_radio=1",
        "PRAGA":"https://www.youtube.com/watch?v=toKT5MkGv6E&list=RDtoKT5MkGv6E&start_radio=1"
    },
    "Slayer":{
        "Evil Has No Boundaries":"https://www.youtube.com/watch?v=vzD9ePNGXjA&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0",
        "The Antichrist":"https://www.youtube.com/watch?v=tdt6-jJ1_Ew&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=2",
        "Die by the Sword":"https://www.youtube.com/watch?v=yZDNeeQsj0Q&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=3",
        "Fight Till Death":"https://www.youtube.com/watch?v=IIHrX2KwK_w&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=4",
        "Metal Storm / Face the Slayer":"http://youtube.com/watch?v=iI7ElD61o68&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=5",
        "Black Magic":"https://www.youtube.com/watch?v=M9_6Q_r8-eE&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=6",
        "Tormentor":"https://www.youtube.com/watch?v=gPdLtD92MGc&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=7",
        "The Final Command":"http://youtube.com/watch?v=M0RJrAv9TQ8&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=8",
        "Crionics":"http://youtube.com/watch?v=8E6R1IP2dfo&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=9",
        "Show No Mercy":"https://www.youtube.com/watch?v=4-s33cfFMCQ&list=OLAK5uy_kgV4Bq-oIvTC-GIv9l170F0BSj7ePeiD0&index=10",
    }
}
    

st.sidebar.image("mymusic.png")
artista = st.sidebar.selectbox("Selecione  o artista", musicas.keys())
musicas_artistas = musicas[artista]

st.title(artista)
for musica in musicas_artistas.items():
    titulo,link = musica
    st.subheader(titulo)
    st.video(link)