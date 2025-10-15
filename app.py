import streamlit as st
from PIL import Image
import io

st.set_page_config(page_title="Mesclar JPG em PDF", page_icon="🖼️", layout="centered")

st.title("🖼️ Mesclar até 100 arquivos JPG em um único PDF")
st.write("Envie seus arquivos JPG abaixo e clique em **Gerar PDF**.")

# Upload múltiplo
uploaded_files = st.file_uploader(
    "Selecione até 100 imagens JPG",
    type=["jpg", "jpeg"],
    accept_multiple_files=True
)

if uploaded_files:
    st.success(f"{len(uploaded_files)} arquivo(s) carregado(s).")

    # Ordenação opcional
    sort_option = st.radio(
        "Como deseja ordenar as imagens?",
        ["Pela ordem de envio", "Por nome do arquivo (A-Z)"],
        horizontal=True
    )

    if sort_option == "Por nome do arquivo (A-Z)":
        uploaded_files.sort(key=lambda x: x.name.lower())

    # Gerar PDF
    if st.button("📄 Gerar PDF"):
        images = []
        for file in uploaded_files:
            img = Image.open(file).convert("RGB")
            images.append(img)

        if images:
            # Salvar em memória
            pdf_bytes = io.BytesIO()
            images[0].save(pdf_bytes, format="PDF", save_all=True, append_images=images[1:])
            pdf_bytes.seek(0)

            st.success("PDF gerado com sucesso! 🎉")
            st.download_button(
                label="⬇️ Baixar PDF mesclado",
                data=pdf_bytes,
                file_name="imagens_mescladas.pdf",
                mime="application/pdf"
            )
        else:
            st.error("Nenhuma imagem válida encontrada.")
else:
    st.info("Envie seus arquivos JPG acima para começar.")
