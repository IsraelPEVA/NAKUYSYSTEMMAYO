import React, { useEffect } from 'react';
import { View, Text, Pressable } from 'react-native';
import { useRouter } from 'expo-router';
import { useGlobalStore } from './store/useGlobalStore';

declare const alert: (title: string, message: string) => void;

const styles = {
  container: {
    flex: 1,
    padding: 16,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#f0f4ff',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#3730a3',
    marginBottom: 32,
  },
  statusContainer: {
    padding: 16,
    borderRadius: 12,
    marginBottom: 24,
    borderWidth: 2,
  },
  connected: {
    backgroundColor: '#dcfce7',
    borderColor: '#16a34a',
  },
  disconnected: {
    backgroundColor: '#fee2e2',
    borderColor: '#dc2626',
  },
  statusText: {
    fontSize: 18,
    fontWeight: '600',
  },
  gaugeContainer: {
    width: 256,
    height: 256,
    marginBottom: 32,
    alignItems: 'center',
  },
  gaugeText: {
    fontSize: 28,
    fontWeight: 'bold',
    textAlign: 'center',
    marginTop: 8,
  },
  flujoText: {
    textAlign: 'center',
    color: '#3730a3',
    fontSize: 16,
  },
  fugaAlert: {
    backgroundColor: '#fee2e2',
    padding: 16,
    borderRadius: 12,
    marginBottom: 24,
    borderWidth: 2,
    borderColor: '#dc2626',
  },
  fugaText: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#dc2626',
  },
  button: {
    paddingHorizontal: 48,
    paddingVertical: 16,
    borderRadius: 9999,
    marginBottom: 16,
  },
  buttonGreen: {
    backgroundColor: '#16a34a',
  },
  buttonOrange: {
    backgroundColor: '#ea580c',
  },
  buttonText: {
    fontSize: 18,
    fontWeight: 'bold',
    color: 'white',
  },
  navContainer: {
    flexDirection: 'row',
    gap: 16,
  },
  navButton: {
    backgroundColor: '#3730a3',
    paddingHorizontal: 24,
    paddingVertical: 12,
    borderRadius: 8,
  },
  navText: {
    color: 'white',
    fontWeight: '600',
  },
};

export default function Home() {
  const router = useRouter();
  const {
    nivel, pct, flujo, fuga, valvula, conectado,
    fetchNivel, toggleValvula,
    ultima_act, usuario, pantalla, modo_real
  } = useGlobalStore();

  useEffect(() => {
if (pantalla !== 'splash' && modo_real) {
      fetchNivel();
      const interval = setInterval(fetchNivel, 3000);
      return () => clearInterval(interval);
    }
  }, [pantalla]);

  const handleToggle = async () => {
    const success = await toggleValvula();
    if (!success) {
      alert('Error', 'No se pudo controlar la válvula');
    }
  };

  const GaugePlaceholder = ({ value }: { value: number }) => (
    <View style={[styles.gaugeContainer, { backgroundColor: value > 80 ? '#16a34a' : value > 50 ? '#eab308' : '#f59e0b' }]} />
  );

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Nakuy {usuario || 'Smart'}</Text>
      
      <View style={[styles.statusContainer, conectado ? styles.connected : styles.disconnected]}>
        <Text style={styles.statusText}>
          {conectado ? '🟢 Conectado' : '🔴 Desconectado'}
        </Text>
        <Text>{ultima_act}</Text>
      </View>

      <GaugePlaceholder value={pct} />
      <Text style={styles.gaugeText}>{nivel.toFixed(0)}L ({pct.toFixed(0)}%)</Text>
      <Text style={styles.flujoText}>Flujo: {flujo.toFixed(1)} L/min</Text>

      {fuga && (
        <View style={styles.fugaAlert}>
          <Text style={styles.fugaText}>🚨 Fuga detectada!</Text>
        </View>
      )}

      <Pressable style={[styles.button, valvula ? styles.buttonGreen : styles.buttonOrange]} onPress={handleToggle}>
        <Text style={styles.buttonText}>
          {valvula ? 'Válvula ABIERTA ✅' : 'Abrir Válvula 🔓'}
        </Text>
      </Pressable>

      <View style={styles.navContainer}>
        <Pressable style={styles.navButton} onPress={() => router.push('/prototipo')}>
          <Text style={styles.navText}>Prototipo</Text>
        </Pressable>
        <Pressable style={styles.navButton} onPress={() => router.push('/login')}>
          <Text style={styles.navText}>Login</Text>
        </Pressable>
      </View>
    </View>
  );
}

