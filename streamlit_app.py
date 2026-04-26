import streamlit as st
import datetime

# Setup and Hardware Mapping
venue_hardware = {
    "Great Hall": "85\" Rolling TV",
        "Parlor": "House Projector",
            "Sun Room": "Credenza TV",
                "Activity Hall": "House Projector",
                    "Vista": "85\" Rolling TV"
                    }

                    st.set_page_config(page_title="AV Technical Intake", page_icon="🎙️")
                    st.title("Park Event Form (PEF) Generator")
                    st.markdown("Use this tool to generate the standard technical summary for the PEF.")

                    # --- INPUT SECTION ---
                    with st.sidebar:
                        st.header("Event Details")
                            event_date = st.date_input("Event Date", datetime.date.today() + datetime.timedelta(days=14))
                                start_time = st.time_input("Event Start Time", datetime.time(18, 0))
                                    venue = st.selectbox("Venue", list(venue_hardware.keys()))
                                        
                                        st.header("Technical Requirements")
                                        col1, col2 = st.columns(2)

                                        with col1:
                                            mic_type = st.selectbox("Microphone Type", ["Handheld", "Podium", "Headset"])
                                                tech_on_site = st.checkbox("Technician On Site (Operator)")

                                                with col2:
                                                    laptop_source = st.radio("Laptop Source", ["Ours", "Theirs"])

                                                    # --- LOGIC ENGINE ---
                                                    vet_date = event_date - datetime.timedelta(days=7)
                                                    # Use a dummy date to combine with time for subtraction
                                                    dummy_dt = datetime.datetime.combine(event_date, start_time)
                                                    show_ready = (dummy_dt - datetime.timedelta(hours=1)).time()

                                                    # Narrative Construction
                                                    output = []
                                                    output.append(f"• SHOW READY: {show_ready.strftime('%I:%M %p')} (1 hour prior to start).")

                                                    if mic_type == "Headset":
                                                        tech_on_site = True
                                                            output.append("• AUDIO: Headset Microphone (Technician On Site Required).")
                                                            else:
                                                                output.append(f"• AUDIO: {mic_type} configuration.")

                                                                output.append(f"• VISUAL: {venue} - {venue_hardware[venue]}.")

                                                                if tech_on_site:
                                                                    output.append("• SPATIAL: Dedicated 4ft technical footprint required for Technician.")

                                                                    if laptop_source == "Ours":
                                                                        output.append(f"• MEDIA: Internal Playback (Files due by {vet_date.strftime('%m/%d/%Y')}).")
                                                                        else:
                                                                            output.append("• INPUT: Client Laptop (Technician must verify signal path).")

                                                                            final_text = "\n".join(output)

                                                                            # --- OUTPUT SECTION ---
                                                                            st.subheader("PEF Narrative Output")
                                                                            st.code(final_text, language="text")
                                                                            st.info("Copy the block above and paste it directly into the AV section of the PEF.")

                                                                            # Client Checklist
                                                                            st.subheader("Client Instructions")
                                                                            st.write(f"1. **Show Ready:** Systems ready by {show_ready.strftime('%I:%M %p')}.")
                                                                            st.write(f"2. **Media Deadline:** Files due by {vet_date.strftime('%m/%d/%Y')}.")
                                                                            if tech_on_site:
                                                                                st.write("3. **Workspace:** 4ft workspace required for the Technician.")
                                                                                